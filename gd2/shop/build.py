"""Builds the shop: `python -m gd2.shop.build [--people N] [--photos] [--out DIR]`.

source/ -> people -> their years with the shop (in parallel) -> test orders -> everybody else's purchases -> store/ and hidden/.
The same source and seed give identical files. Without --photos the store names photos that do not exist yet.
"""

from __future__ import annotations

import os

os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")  # four processes; also keeps sums the same from run to run

import argparse
import gzip
import json
import pickle
import shutil
import time
from collections.abc import Iterable, Iterator
from concurrent.futures import ProcessPoolExecutor
from dataclasses import asdict, is_dataclass
from datetime import date, datetime
from pathlib import Path
from random import Random
from types import SimpleNamespace
from typing import Any

from ..schema import DATA_DIR
from . import background, picks, shopping
from . import photos as camera
from .goods import load_catalogue, load_circumstances
from .markov import Tally
from .phrases import Bank
from .shopping import History, Shopper, World
from .store import load_store
from .talk import converse
from .types import Person, Scene, ServiceAgent
from .wants import Shelf

PEOPLE = 17_000
CHUNK = 60
PACKED = {"product_months", "orders", "returns", "conversations"}
COUNTED = ("shopping", "dialogue", "mood", "case")  # chains whose moves are counted against the odds they were drawn from
CLOCK_END = "2027-01-01"  # nothing later is on record

_world: World | None = None
_crowd: background.Crowd | None = None


def load_agents(path: Path | None = None) -> list[ServiceAgent]:
    rows = [json.loads(x) for x in (path or DATA_DIR / "source" / "agents.jsonl").read_text(encoding="utf-8").splitlines() if x]
    return [ServiceAgent(**r | {"hired": date.fromisoformat(r["hired"]), "left": date.fromisoformat(r["left"]) if r["left"] else None}) for r in rows]


def make_world() -> World:
    bank = Bank.load()
    kinds, products = load_circumstances(), load_catalogue()
    can_end = {k for k in kinds if bank.has("customer", "give_circumstance", f"{k}/ended")}
    world = World(Shelf(products, kinds), load_agents(), lambda b: converse(b, bank, Random(b.seed), world.tallies), bank.defects, can_end)
    return world


def _start() -> None:
    global _world
    _world = make_world()


def _live(people: list[Person]) -> tuple[bytes, dict[str, Any], background.Crowd]:
    assert _world
    _world.tallies = {name: Tally() for name in COUNTED}
    crowd = background.Crowd(len(_world.shelf.products), datetime.combine(picks.TEST[0], datetime.min.time()))
    out = []
    for p in people:
        h = Shopper(p, _world).live()
        crowd.add(h, _world.shelf)
        out.append(h)
    counts = {name: SimpleNamespace(counts=dict(t.counts), expected={a: dict(row) for a, row in t.expected.items()}) for name, t in _world.tallies.items()}
    return pickle.dumps(out, protocol=5), counts, crowd


def simulate(people: list[Person], processes: int) -> tuple[dict[str, History], dict[str, Tally], background.Crowd]:
    chunks = [people[i : i + CHUNK] for i in range(0, len(people), CHUNK)]
    histories, tallies, crowd = {}, {name: Tally() for name in COUNTED}, None
    pool = ProcessPoolExecutor(processes, initializer=_start) if processes > 1 else None  # unlike Pool, it notices when a worker dies
    if pool is None:
        _start()
    try:
        for packed, counted, c in (pool.map if pool else map)(_live, chunks):  # in order, so that sums come out the same
            for h in pickle.loads(packed):
                histories[h.person.person_id] = h
            for name, tally in counted.items():
                tallies[name].merge(tally)
            crowd = c if crowd is None else (crowd.merge(c) or crowd)
    finally:
        if pool:
            pool.shutdown(cancel_futures=True)
    return histories, tallies, crowd


# --- the store ---------------------------------------------------------------------------------------------------------------------------


def line_record(shelf: Shelf, x: shopping.Line, with_id: bool = True) -> dict[str, Any]:
    sku = shelf.products[x.i].sku
    out = {"sku": f"{sku}-{x.size.replace('/', '')}" if x.size else sku, "size": x.size, "qty": x.qty, "unit_price": x.price, "discount_pct": x.discount}
    return ({"line_id": x.line_id} | out) if with_id else out


def store_tables(shelf: Shelf, histories: dict[str, History], tests: list[picks.Pick], past: list[picks.Pick], agents: list[ServiceAgent],
                 crowd: background.Crowd) -> dict[str, list[dict[str, Any]]]:  # fmt: skip
    """Test customers have no records from their last test order on. IDs are hashes, and rows are in their order, so neither tells a set or a side."""
    ends = {t.history.person.person_id: t.as_of.isoformat(timespec="seconds") for t in sorted(tests, key=lambda t: t.as_of)}
    out: dict[str, list[dict[str, Any]]] = {k: [] for k in ("customers", "orders", "returns", "conversations")}
    for h in histories.values():
        end = ends.get(h.person.person_id, CLOCK_END)
        out["customers"].append(h.customer)
        there = set()
        for o in h.orders:
            if o.at.isoformat() < end:
                there.add(o.order_id)
                out["orders"].append({"order_id": o.order_id, "customer_id": h.customer["customer_id"], "ordered_at": o.at.isoformat(timespec="seconds"),
                                      "gift_option": o.gift_option, "ship_to": o.ship_to, "lines": [line_record(shelf, x) for x in o.lines]})  # fmt: skip
        out["returns"] += [r for r in h.returns if r["order_id"] in there and r["opened_at"] < end]  # how it ends may lie in the future: the store hides that
        out["conversations"] += [t for t in h.talks if t["started_at"] < end and t["ended_at"] < CLOCK_END and (t["order_id"] is None or t["order_id"] in there)]
    out["checkouts"] = [
        {"checkout_id": t.id, "customer_id": t.history.customer["customer_id"], "as_of": t.as_of.isoformat(timespec="seconds"),
         "gift_option": t.gift_option, "ship_to": t.ship_to, "line": line_record(shelf, t.line, with_id=False)} for t in tests
    ]  # fmt: skip
    out["past"] = [dict(zip(("order_id", "line_id"), t.id.split("/"))) for t in past]
    out["products"] = [dict(p.store) for p in shelf.products]
    out["agents"] = [{"agent_id": a.agent_id, "first_name": a.name, "team": f"{'/'.join(a.channels)} support"} for a in agents]
    out["product_months"] = list(background.product_months(shelf, crowd))
    keys = {"customers": "customer_id", "conversations": "conversation_id", "checkouts": "checkout_id", "agents": "agent_id"}
    for name, rows in out.items():
        if name in keys:
            rows.sort(key=lambda r, key=keys[name]: r[key])
        elif name in ("orders", "returns", "past"):
            rows.sort(key=lambda r: (r["order_id"], r.get("line_id", "")))
    return out


def plain(value: Any) -> Any:
    if is_dataclass(value) and not isinstance(value, type):
        return asdict(value)
    if isinstance(value, date | datetime):
        return value.isoformat()
    if isinstance(value, set | frozenset):
        return sorted(value)
    raise TypeError(type(value))


def write(path: Path, rows: Iterable[Any], pack: bool = False) -> int:
    path = path.with_name(path.name + ".gz") if pack else path
    data = "".join(json.dumps(r, ensure_ascii=False, separators=(",", ":"), default=plain) + "\n" for r in rows).encode()
    path.write_bytes(gzip.compress(data, 9, mtime=0) if pack else data)
    return len(data)


def hidden_lines(shelf: Shelf, histories: dict[str, History]) -> Iterator[dict[str, Any]]:
    for h in histories.values():
        for o in h.orders:
            for x in o.lines:
                yield {"order_id": o.order_id, "line_id": x.line_id, "person_id": h.person.person_id, "sku": shelf.products[x.i].sku,
                       "source": x.source, "p_return": round(x.p, 5), "returned": x.returned, "wanted": x.wants, "denied": x.denied, "unsent": x.unsent, "cause": x.cause if x.wants else None, "clash": x.clash,
                       "relationship": o.state}  # fmt: skip


def _scene_rows(hidden: Path) -> dict[str, str]:
    path = hidden / "scenes.jsonl"
    return {json.loads(row)["photo_id"]: row for row in path.read_text(encoding="utf-8").splitlines()} if path.exists() else {}


def build(people: list[Person], out: Path, processes: int = 4, photos: bool = False, sizes: dict[str, int] = picks.SIZES,
          say: Any = print) -> dict[str, Any]:  # fmt: skip
    began = time.time()
    clocked = lambda text: say(f"{time.time() - began:6.0f} s  {text}")
    histories, tallies, crowd = simulate(people, processes)
    clocked(f"{len(histories):,} lives with the shop")
    if _world is None:
        _start()
    world = _world
    shelf = world.shelf
    daily, pairs, past = picks.choose_all(histories, world, sizes)
    clocked(f"{len(daily):,} everyday orders, {len(pairs):,} pairs of twins, {len(past):,} past lines")
    tests = daily + [x for pair in pairs for x in pair]
    tables = store_tables(shelf, histories, tests, past, world.agents, crowd)

    store, hidden = out / "store", out / "hidden"
    drawn = _scene_rows(hidden)
    for folder in (store, hidden):
        folder.mkdir(parents=True, exist_ok=True)
        for old in folder.iterdir():
            if old.name not in (".gitkeep", "photos"):
                shutil.rmtree(old) if old.is_dir() else old.unlink()
    for name, rows in tables.items():
        write(store / f"{name}.jsonl", rows, name in PACKED)
    shoppers = {x.history.person.person_id: Shopper(x.history.person, world) for x in tests + past}
    truth = [picks.truth_of(x, shoppers[x.history.person.person_id]) for x in tests + past]
    write(hidden / "truth.jsonl", sorted(truth, key=lambda r: r["id"]))
    write(hidden / "people.jsonl", (h.person for h in histories.values()), pack=True)
    write(hidden / "lines.jsonl", hidden_lines(shelf, histories), pack=True)
    write(hidden / "talks.jsonl", (n for h in histories.values() for n in h.notes), pack=True)
    shown = {p for t in tables["conversations"] for m in t["messages"] for p in m["photos"]}
    scenes = sorted((s for h in histories.values() for s in h.scenes if s.photo_id in shown), key=lambda s: s.photo_id)
    write(hidden / "scenes.jsonl", scenes)
    write(hidden / "relationship.jsonl", ({"person_id": h.person.person_id, "first_month": h.first_month, "fickle": h.fickle, "states": h.states,
                                           "kicks": h.kicks} for h in histories.values()), pack=True)  # fmt: skip
    write(hidden / "channels.jsonl", ({"from": a, "to": b, "given": g} for h in histories.values() for a, b, g in h.contacts), pack=True)
    write(hidden / "moves.jsonl", ({"chain": name, "from": a, "to": b, "n": tally.counts[a][b], "expected": round(e, 6)} for name, tally in tallies.items()
                                   for a, row in sorted(tally.expected.items()) for b, e in sorted(row.items())), pack=True)  # fmt: skip
    clocked("files written")
    for scene in scenes:
        camera.validate(scene)
    same = {name for name, row in _scene_rows(hidden).items() if drawn.get(name) == row}
    for old in (store / "photos").glob("*"):  # a photo of a scene that is as before is still right
        if old.stem not in same:
            old.unlink()
    if photos:
        camera.render(scenes, store / "photos", workers=processes, resume=True)
        clocked(f"{len(scenes):,} photos")
    load_store(store, photos=photos)
    clocked("the store passes its checks")
    return {"histories": histories, "daily": daily, "pairs": pairs, "past": past, "tables": tables, "truth": truth, "scenes": scenes, "world": world}


def render(out: Path, processes: int = 2, say: Any = print) -> int:
    """The photos alone, from hidden/scenes.jsonl. Goes on where it stopped."""
    scenes = [Scene(**json.loads(row)) for row in _scene_rows(out / "hidden").values()]
    camera.render(scenes, out / "store" / "photos", workers=processes, resume=True)
    load_store(out / "store", photos=True)
    say(f"{len(scenes):,} photos; the store passes its checks")
    return len(scenes)


def trial_people(n: int, seed: int) -> list[Person]:
    """Other people, and other luck for them: every draw hangs on the person's id."""
    from .people import build_people

    people = build_people(n, seed=seed)
    for p in people if seed != 1 else ():
        p.person_id = f"s{seed}{p.person_id}"
    return people


def main() -> None:
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument("--people", type=int, default=PEOPLE)
    args.add_argument("--photos", action="store_true", help="render the photos too, which takes far longer. Those of unchanged scenes are kept: delete them after a change to the camera")
    args.add_argument("--render", action="store_true", help="only render the photos of the shop that is there, and go on where it stopped")
    args.add_argument("--processes", type=int, default=4)
    args.add_argument("--out", type=Path, default=DATA_DIR)
    args.add_argument("--seed", type=int, default=1, help="another one gives a trial population, for calibration")
    a = args.parse_args()
    if a.seed != 1 and a.out == DATA_DIR:
        args.error("a trial population needs its own --out")
    if a.render:
        render(a.out, min(a.processes, 3))
        return
    build(trial_people(a.people, a.seed), a.out, a.processes, a.photos)


if __name__ == "__main__":
    main()
