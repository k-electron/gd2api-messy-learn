"""Writes the data of docs/site/data.html and the chain of docs/site/how.html to docs/site/data/ (shapes: docs/site/README.md).

    python tools/build_site_data.py                    # from data/store and data/hidden, after a full build
    python tools/build_site_data.py --sample           # from a trial shop of 720 other people, marked as a sample on the page
    python tools/build_site_data.py --chain-only       # only what needs no shop
    python tools/build_site_data.py --from COPY --photos data/store/photos   # while the photos are still being drawn; COPY has stand-ins

The page shows hidden facts, so only customers who are in no test and no past set can appear on it. The script checks that at the end.
"""

from __future__ import annotations

import argparse
import gzip
import json
import shutil
import subprocess
import sys
from collections import Counter, defaultdict
from datetime import date
from itertools import groupby
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
OUT = ROOT / "docs" / "site" / "data"
SHOWN = 12
SAMPLE_PEOPLE, SAMPLE_SEED = 720, 77  # another seed than the shop's, so that nobody in the sample can turn up in the test
CENSUS_FIELDS = ("ages", "region", "place", "partnership", "work", "home", "income", "disability", "young", "alone")
VAGUE = {"orders_to_compare", "one_event", "partner_vetoes"}  # no single sentence gives these away, so they make a poor example
Record = dict[str, Any]


def rows(folder: Path, name: str) -> list[Record]:
    plain = folder / f"{name}.jsonl"
    text = plain.read_text(encoding="utf-8") if plain.exists() else gzip.decompress((folder / f"{name}.jsonl.gz").read_bytes()).decode()
    return [json.loads(x) for x in text.splitlines() if x]


def write(name: str, value: Any) -> None:
    path = OUT / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")


# --- the chain of the walk-through -------------------------------------------------------------------------------------------------------


def dialogue() -> Record:
    """The real tables of gd2/shop/talk.py for one agent in a chat: the odds of the next act for each mood, and of the next mood for each
    kind of thing an agent can do."""
    from gd2.shop import talk

    given = {"channel": "chat", "style": "warm", "strictness": 0.35}
    acts = [a for a in talk.ACTS]
    moves = {mood: {a: {b: round(p, 4) for b, p in talk.DIALOGUE.probabilities(a, mood=mood, **given).items() if p > 0.005} for a in acts}
             for mood in talk.MOODS}  # fmt: skip
    kinds = ("neutral", "good", "bad", "empathy")
    moods = {kind: {m: {b: round(p, 4) for b, p in talk.MOOD.probabilities(m, temper=0.5, act=None if kind == "neutral" else kind).items() if p > 0.004}
                    for m in talk.MOODS} for kind in kinds}  # fmt: skip
    return {"source": "gd2/shop/talk.py", "acts": acts, "moves": moves, "moods": moods, "feel": talk.FEEL}


# --- what happened in a life, in words ---------------------------------------------------------------------------------------------------

EVENTS = {
    "birth": "{} was born", "moved_home": "moved home", "bought_home": "bought a home", "married": "married {}", "separated": "separated from {}",
    "divorced": "got divorced", "widowed": "lost {}", "bereavement": "lost a close relative", "moved_in_together": "moved in with {}",
    "new_job": "started a new job", "job_loss": "lost the job", "retired": "retired", "started_school": "went back to school", "graduated": "graduated",
    "stopped_work": "stopped working", "back_to_work": "looked for work again", "partner_job_loss": "{} lost the job", "partner_new_job": "{} found a new job",
    "partner_retired": "{} retired", "child_left_home": "{} moved out", "child_returned": "{} moved back in", "grandchild": "became a grandparent of {}",
    "became_carer": "began to look after a parent", "relative_moved_in": "a parent moved in", "illness": "was ill: {}", "injury": "an injury: {}",
    "limitation": "a lasting limitation: {}", "recovered": "recovered: {}", "new_pet": "got a {}", "pet_died": "lost the {}", "new_hobby": "took up {}",
    "dropped_hobby": "gave up {}", "income_up": "earns more", "income_down": "earns less", "expecting": "a baby is on the way", "new_provider": "changed the internet provider",
    "new_tv": "bought a new TV", "switched_phone": "switched phones", "weight_change": "changed size", "doctor_cleared": "got the doctor's all-clear",
    "operation": "had an operation", "faded": "a dislike faded",
}  # fmt: skip
HEALTH_EVENTS = {"illness", "injury", "limitation", "recovered", "operation", "doctor_cleared", "weight_change"}
HOME_EVENTS = {"moved_home", "bought_home", "new_provider", "new_tv", "switched_phone"}
WORK_EVENTS = {"new_job", "job_loss", "retired", "started_school", "graduated", "stopped_work", "back_to_work", "income_up", "income_down"}


def event(e: Record) -> Record:
    kind, note = e["event"], (e.get("note") or "").replace("_", " ")
    text = EVENTS.get(kind, kind.replace("_", " "))
    text = text.format(note or "someone").replace(" : ", ": ")
    side = "health" if kind in HEALTH_EVENTS else "home" if kind in HOME_EVENTS else "work" if kind in WORK_EVENTS else "taste" if "hobby" in kind else "family"
    return {"when": e["when"], "what": kind, "side": side, "text": text}


def spells(states: list[str]) -> list[list[Any]]:
    """[state, months] in order."""
    return [[state, len(list(same))] for state, same in groupby(states)]


# --- the shop ----------------------------------------------------------------------------------------------------------------------------


class Shop:
    def __init__(self, folder: Path) -> None:
        store, hidden = folder / "store", folder / "hidden"
        self.store, self.hidden = store, hidden
        self.customers = {c["customer_id"]: c for c in rows(store, "customers")}
        self.products = {p["sku"]: p for p in rows(store, "products")}
        self.agents = {a["agent_id"]: a for a in rows(store, "agents")}
        self.orders, self.talks = defaultdict(list), defaultdict(list)
        for o in rows(store, "orders"):
            self.orders[o["customer_id"]].append(o)
        for t in rows(store, "conversations"):
            self.talks[t["customer_id"]].append(t)
        self.returns = {(r["order_id"], r["line_id"]): r for r in rows(store, "returns")}
        self.people = {p["person_id"]: p for p in rows(hidden, "people")}
        self.lines = {(x["order_id"], x["line_id"]): x for x in rows(hidden, "lines")}
        self.notes = {n["conversation_id"]: n for n in rows(hidden, "talks")}
        self.scenes = {s["photo_id"]: s for s in rows(hidden, "scenes")}
        self.feelings = {r["person_id"]: r for r in rows(hidden, "relationship")}
        self.person_of = {o["customer_id"]: self.lines[o["order_id"], x["line_id"]]["person_id"] for os in self.orders.values() for o in os for x in o["lines"][:1]}
        checked = {c["customer_id"] for c in rows(store, "checkouts")}
        past = {p["order_id"] for p in rows(store, "past")}
        self.barred = checked | {c for c, os in self.orders.items() if any(o["order_id"] in past for o in os)}
        self.barred_people = {t["person_id"] for t in rows(hidden, "truth")}

    def free(self) -> list[str]:
        """Customers in no test and no past set."""
        return sorted(c for c, p in self.person_of.items() if c not in self.barred and p not in self.barred_people)


def told_in(shop: Shop, customer: str) -> list[Record]:
    own = {x["kind"] for x in shop.people[shop.person_of[customer]]["circumstances"]}
    return [{"kind": kind, "how": how, "conversation": t["conversation_id"], "message": at}
            for t in shop.talks[customer] for kind, how, at in shop.notes[t["conversation_id"]]["told"] if kind in own]  # the rest is about others


def choose(shop: Shop, count: int) -> list[str]:
    """A dozen who differ: every pick is the customer who adds most that the page does not show yet."""
    offers = {}
    for c in shop.free():
        talks, told, p = shop.talks[c], told_in(shop, c), shop.people[shop.person_of[c]]
        if not (3 <= len(talks) <= 14 and 6 <= len(shop.orders[c]) <= 60 and told):
            continue
        age = 2026 - int(p["born"][:4])
        clash = any(shop.lines[o["order_id"], x["line_id"]]["clash"] for o in shop.orders[c] for x in o["lines"])
        offers[c] = {f"channel {t['channel']}" for t in talks} | {f"told {t['kind']}" for t in told} | {f"how {t['how']}" for t in told} | {
            f"voice {p['voice']}", f"region {p['demography']['region']}", f"age {age // 12}", f"work {p['demography']['work']}", f"place {p['demography']['place']}",
            f"gender {p['gender']}", f"clash {clash}", f"photo {any(m['photos'] for t in talks for m in t['messages'])}", *(f"outcome {t['outcome']}" for t in talks),
            *(f"pet {x['kind']}" for x in p["pets"]),
            *("never sent" for t in talks if (r := shop.returns.get((t["order_id"], t["line_id"]))) and (r["outcome"], r["via"]) == ("not_sent", t["channel"]))}  # fmt: skip
    weight = lambda feature: 4 if feature in ("how ended", "how photo", "photo True", "clash True", "outcome refused", "never sent") else 1
    seen: Counter[str] = Counter()
    out: list[str] = []
    while offers and len(out) < count:
        case = ("outcome refused", "never sent")[len(out)] if len(out) < 2 else ""  # one was turned down with a return, one never sent an approved one
        best = max(sorted([c for c in offers if case in offers[c]] or offers), key=lambda c: sum(weight(f) / (1 + 2 * seen[f]) for f in offers[c]) - len(shop.talks[c]) * 0.05)
        out.append(best)
        seen.update(offers.pop(best))
    return out


def customer(shop: Shop, c: str, meaning: dict[str, str]) -> Record:
    person = shop.people[shop.person_of[c]]
    told, feelings = told_in(shop, c), shop.feelings[person["person_id"]]
    by_kind = defaultdict(list)
    for t in told:
        by_kind[t["kind"]].append({k: t[k] for k in ("how", "conversation", "message")})
    record, d = shop.customers[c], person["demography"]
    orders = []
    for o in sorted(shop.orders[c], key=lambda o: o["ordered_at"]):
        lines = []
        for x in o["lines"]:
            truth, back = shop.lines[o["order_id"], x["line_id"]], shop.returns.get((o["order_id"], x["line_id"]))
            sku = truth["sku"]
            lines.append({"line": x["line_id"], "title": shop.products[sku]["title"], "kind": shop.products[sku]["subcategory"], "price": x["unit_price"], "size": x["size"],
                          "qty": x["qty"], "odds": round(truth["p_return"], 3), "clash": truth["clash"], "cause": truth["cause"],
                          "back": {k: back[k] for k in ("returned_at", "reason", "via", "outcome")} | {"denied": truth.get("denied"), "closed_at": back.get("closed_at")} if back else None})  # fmt: skip
        orders.append({"id": o["order_id"], "at": o["ordered_at"][:10], "gift": o["gift_option"], "lines": lines})
    talks = []
    for t in sorted(shop.talks[c], key=lambda t: t["started_at"]):
        note = shop.notes[t["conversation_id"]]
        marks = defaultdict(list)
        for kind, how, at in note["told"]:
            marks[at].append([kind, how])
        messages = [{"at": m["at"][:16], "from": m["from"], "text": m["text"], "photos": m["photos"], "mood": note["moods"][i], "acts": note["acts"][i].split("+")}
                    | ({"told": marks[i]} if i in marks else {}) for i, m in enumerate(t["messages"])]  # fmt: skip
        title = shop.products[shop.lines[t["order_id"], t["line_id"]]["sku"]]["title"] if t["order_id"] else product_title(shop, t["sku"])
        talks.append({"id": t["conversation_id"], "channel": t["channel"], "topic": t["topic_code"], "at": t["started_at"][:16], "agent": t["agent_id"],
                      "agent_name": shop.agents[t["agent_id"]]["first_name"], "order": t["order_id"], "line": t["line_id"], "about": title, "outcome": t["outcome"], "messages": messages})  # fmt: skip
    return {
        "name": person["name"], "age": age_at(person["born"], "2026-12-31"), "backstory": person["backstory"], "voice": person["voice"], "traits": person["traits"],
        "record": {"id": c, "account_opened": record["account_opened"], "region": record["region"], "marketing": record["marketing_opt_in"]},
        "setting": d["setting"], "life": [event(e) for e in person["life"]], "states": {k: spells(v) for k, v in person["states"].items()},
        "shop_states": {"from": feelings["first_month"], "spells": spells(feelings["states"])},
        "facts": [{"kind": x["kind"], "meaning": meaning[x["kind"]], "since": x["since"] if x["since"] >= "2021" else None, "until": x["until"] if (x["until"] or "9") < "2027" else None,
                   "told": by_kind.get(x["kind"], [])} for x in person["circumstances"]],
        "orders": orders, "conversations": talks,
    }  # fmt: skip


def product_title(shop: Shop, sku: str | None) -> str | None:
    """A conversation may name a size's SKU."""
    while sku and sku not in shop.products and "-" in sku:
        sku = sku.rsplit("-", 1)[0]
    return shop.products[sku]["title"] if sku in shop.products else None


def age_at(born: str, day: str) -> int:
    return int(day[:4]) - int(born[:4]) - (day[5:] < born[5:])


def summary(number: int, c: Record) -> Record:
    told = [f for f in c["facts"] if f["told"]]
    lines = [x for o in c["orders"] for x in o["lines"]]
    return {
        "file": f"customers/{number:02}.json", "name": c["name"], "age": c["age"], "region": c["record"]["region"], "line": first_sentence(c["backstory"], c["name"]),
        "orders": len(c["orders"]), "returned": sum(bool(x["back"] and x["back"]["returned_at"]) for x in lines),
        "channels": dict(Counter(t["channel"] for t in c["conversations"])), "photos": sum(len(m["photos"]) for t in c["conversations"] for m in t["messages"]),
        "told": [f["meaning"] for f in told], "untold": sum(not f["told"] for f in c["facts"]),
    }  # fmt: skip


def first_sentence(story: str, name: str) -> str:
    return story.split(". ")[0].rstrip(".") + "."


def agents_of(shop: Shop) -> list[Record]:
    source = [json.loads(x) for x in (ROOT / "data/source/agents.jsonl").read_text(encoding="utf-8").splitlines() if x]
    count, refused = Counter(), Counter()
    for ts in shop.talks.values():
        for t in ts:
            count[t["agent_id"]] += 1
            refused[t["agent_id"]] += t["outcome"] == "refused"
    out = []
    for a in source:
        says = [h["text"] for h in a["habits"] if "{" not in h["text"]][:3]
        out.append({"id": a["agent_id"], "name": a["name"], "story": a["backstory"], "style": a["style"], "patience": a["patience"], "strictness": a["strictness"],
                    "listening": a["listening"], "accuracy": a["accuracy"], "channels": a["channels"], "hired": a["hired"], "left": a["left"], "says": says,
                    "conversations": count[a["agent_id"]], "refused": refused[a["agent_id"]]})  # fmt: skip
    return out


def population(shop: Shop) -> Record:
    from gd2.shop.people import census, snapshot
    from gd2.shop.types import Person

    day = date(2024, 7, 1)
    people = [Person(**p | {"born": date.fromisoformat(p["born"])} | {"demography": dated(p["demography"])}
                     | {"household": [dated(m) for m in p["household"]]}) for p in shop.people.values()]  # fmt: skip
    seen = [s for p in people if (s := snapshot(p, day))]
    targets = census()[0]["targets"]
    fields = [{"field": f, "rows": [[value, round(share, 4), round(sum(s[f] == value for s in seen) / len(seen), 4)] for value, share in targets[f].items()]} for f in CENSUS_FIELDS]
    return {"people": len(seen), "day": day.isoformat(), "source": "US Census Bureau, American Community Survey 2024", "fields": fields}


def dated(value: Any) -> Any:
    """ISO strings back to dates, wherever they stand."""
    if isinstance(value, dict):
        return {k: dated(v) for k, v in value.items()}
    if isinstance(value, list):
        return [dated(v) for v in value]
    if isinstance(value, str) and len(value) == 10 and value[4] == value[7] == "-" and value[:4].isdigit():
        return date.fromisoformat(value)
    return value


def chains(shop: Shop) -> list[Record]:
    path = shop.hidden / "chains.json"
    if not path.exists():
        subprocess.run([sys.executable, "-m", "gd2.shop.chains", "--dir", str(shop.hidden)], cwd=ROOT, check=True, stdout=subprocess.DEVNULL)
    found = json.loads(path.read_text())
    keep = ("moves", "gap", "where", "departures_there", "p", "passes")
    small = {"relationship", "channel", "mood", "case", "dialogue"}
    return [{"name": name} | {k: one[k] for k in keep} | ({"intended": one["intended"], "estimated": one["estimated"]} if name in small else {})
            for name, one in found.items()]  # fmt: skip


def totals(shop: Shop) -> Record:
    talks = [t for ts in shop.talks.values() for t in ts]
    lines = sum(len(o["lines"]) for os in shop.orders.values() for o in os)
    back = sum(bool(r["returned_at"]) for r in shop.returns.values())
    told = sum(bool(shop.notes[t["conversation_id"]]["told"]) for t in talks)
    return {
        "customers": len(shop.customers), "orders": sum(map(len, shop.orders.values())), "lines": lines, "returned": back,
        "conversations": len(talks), "messages": sum(len(t["messages"]) for t in talks), "photos": sum(len(m["photos"]) for t in talks for m in t["messages"]),
        "channels": dict(Counter(t["channel"] for t in talks).most_common()), "topics": dict(Counter(t["topic_code"] for t in talks).most_common()),
        "with_fact": told, "talked": sum(bool(ts) for ts in shop.talks.values()),
    }  # fmt: skip


def request(shop: Shop, chosen: list[str], sample: bool) -> Record | None:
    """What Google would get about an ordinary order of one of the people shown: the last one that runs into something they had told."""
    from gd2.client import MODEL, estimate_tokens
    from gd2.shop.store import load_store
    from gd2.shop.view import build_past, readable

    best = None
    for c in chosen:
        first: dict[str, str] = {}
        for t in shop.talks[c]:
            for kind, how, _ in shop.notes[t["conversation_id"]]["told"]:
                if how in ("now", "photo"):
                    first[kind] = min(first.get(kind, "9"), t["ended_at"])
        for o in shop.orders[c]:
            for x in o["lines"]:
                kinds = [k for k in shop.lines[o["order_id"], x["line_id"]]["clash"] if first.get(k, "9") < o["ordered_at"] and k not in VAGUE]
                if kinds and (best is None or o["ordered_at"] > best[0]):
                    best = (o["ordered_at"], o["order_id"], x["line_id"], c, kinds)
    if best is None:
        return None
    if sample:  # the trial shop's photos may not be drawn
        from PIL import Image

        (shop.store / "photos").mkdir(exist_ok=True)
        for photo in (p for ts in shop.talks.values() for t in ts for m in t["messages"] for p in m["photos"]):
            if not (file := shop.store / "photos" / f"{photo}.jpg").exists():
                Image.new("RGB", (8, 6), "#999").save(file)
    item = build_past(load_store(shop.store), (best[1], best[2]))
    text = readable(item).split("\n", 0)[0].replace(str(shop.store) + "/", "")
    size = estimate_tokens({"model": MODEL, "input": item.input, "questions": item.questions})
    return {"customer": f"customers/{chosen.index(best[3]) + 1:02}.json", "kinds": best[4], "tokens": size, "text": text}


def source(name: str) -> list[Record]:
    return [json.loads(x) for x in (ROOT / "data" / "source" / name).read_text(encoding="utf-8").splitlines() if x]


def meanings() -> dict[str, str]:
    return {k["id"]: k["meaning"] for k in source("circumstances.jsonl")}


def counts() -> dict[str, int | str]:
    """How much went into the shop, and what it came to. The pages show these wherever they say `data-count`."""
    bank = (ROOT / "data/source/bank").glob("*.jsonl")
    built = ROOT / "data/store/customers.jsonl"
    shop = {"customers": sum(1 for _ in built.open(encoding="utf-8"))} if built.exists() else {}
    return shop | test_sizes() | rates() | {"kinds": len(source("circumstances.jsonl")), "agents": len(source("agents.jsonl")), "products": len(source("catalogue.jsonl")),
            "phrases": len({x["text"] for p in bank for x in source(f"bank/{p.name}")})}  # the same words can stand there for several uses


def test_sizes() -> dict[str, int]:
    path = ROOT / "data/hidden/truth.jsonl"
    if not path.exists():
        return {}
    from gd2.shop.live import LEFT_OUT

    truth = [t for t in rows(path.parent, "truth") if t["id"] not in LEFT_OUT]  # neither sent nor scored
    everyday, twins = ([t for t in truth if t["set"] == kind] for kind in ("everyday", "twin"))
    return {"everyday": len(everyday), "everyday_customers": len({t["person_id"] for t in everyday}), "pairs": len(twins) // 2, "asked": len(everyday) + len(twins),
            "hard_pairs": len({t["twin_id"] for t in twins if t["partner"] != "silent"}), "past": sum(t["set"] == "past" for t in truth)}  # fmt: skip


def rates() -> dict[str, str]:
    path = ROOT / "data/hidden/benchmarks.json"
    found = json.loads(path.read_text(encoding="utf-8"))["rows"] if path.exists() else []
    return {f"rate_{x['id']}": f"{x['value']:.1%}" for x in found if x["group"] == "overall" or x["id"] == "denied"}


# --- all of it ---------------------------------------------------------------------------------------------------------------------------


def make(folder: Path, sample: bool, photos: Path) -> None:
    shop = Shop(folder)
    meaning = meanings()
    chosen = choose(shop, SHOWN)
    assert not {c for c in chosen if c in shop.barred or shop.person_of[c] in shop.barred_people}, "a customer of the test must not be shown"
    for old in ("customers", "photos"):
        shutil.rmtree(OUT / old, ignore_errors=True)
    shown = [customer(shop, c, meaning) for c in chosen]
    for n, c in enumerate(shown, 1):
        c["pictures"] = []
        for photo in (p for t in c["conversations"] for m in t["messages"] for p in m["photos"]):
            source = photos / f"{photo}.jpg"
            if source.exists() and source.stat().st_size > 2000:  # not a stand-in
                (OUT / "photos").mkdir(exist_ok=True)
                shutil.copyfile(source, OUT / "photos" / source.name)
                c["pictures"].append(photo)
        write(f"customers/{n:02}.json", c)
    write("index.json", {"sample": sample, "totals": totals(shop), "customers": [summary(n, c) for n, c in enumerate(shown, 1)]})
    write("agents.json", agents_of(shop))
    write("population.json", population(shop))
    write("chains.json", chains(shop))
    measured = shop.hidden / "benchmarks.json"  # return and denial rates beside the bands of docs/spec.md, "Calibration"
    write("benchmarks.json", {"sample": sample} | json.loads(measured.read_text(encoding="utf-8")) if measured.exists() else None)
    if one := request(shop, chosen, sample):
        write("request.json", {"sample": sample} | one)
    print(f"{len(shown)} customers: " + ", ".join(f"{c['name']} ({len(c['conversations'])})" for c in shown))


def main() -> None:
    args = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    args.add_argument("--from", dest="folder", type=Path, default=ROOT / "data", help="the folder that holds store/ and hidden/")
    args.add_argument("--photos", type=Path, help="take the pictures from here, while those in the store are only stand-ins")
    args.add_argument("--sample", action="store_true", help="build a small trial shop first, in the folder given by --from or in .gd2/sample")
    args.add_argument("--chain-only", action="store_true")
    a = args.parse_args()
    write("dialogue.json", dialogue())
    write("kinds.json", meanings())
    write("counts.json", counts())
    if a.chain_only:
        return
    if a.sample:
        a.folder = a.folder if a.folder != ROOT / "data" else ROOT / ".gd2" / "sample"
        if not (a.folder / "store" / "customers.jsonl").exists():
            from gd2.shop.build import build
            from gd2.shop.people import build_people

            build(build_people(SAMPLE_PEOPLE, seed=SAMPLE_SEED), a.folder)
    make(a.folder, a.sample, a.photos or a.folder / "store" / "photos")


if __name__ == "__main__":
    main()
