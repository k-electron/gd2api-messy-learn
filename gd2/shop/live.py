"""Which requests a run sends, and in what order. Built from the store alone.

All conditions of one order are asked together, as separate requests, in an order of their own that differs from order to order. Orders of the
same product at the same price on the same day, which is what twins are, come next to each other. Those groups are shuffled in a fixed way, so
that any first part of a run is a fair sample. A run of everything mixes past orders in the same way. So if Google changes something
during the run, all conditions and sets are hit alike.
"""

from __future__ import annotations

import hashlib
from collections.abc import Iterable, Iterator, Sequence
from pathlib import Path
from typing import Any, overload

from ..client import SAFETY, estimate_tokens
from ..quota import Limits
from ..run import Part, folder_of, new_folder, read_meta, stream, stream_together
from ..schema import IMAGE_TOKENS, Item
from . import view
from .store import STORE_DIR, Record, Store, load_store, past_checkout

SEED = "messy-1"
SELECTION = ("past", "conditions", "limit", "tables_share")
# An everyday order and a past line that the leak review of the final shop took out (docs/goals.md): neither asked nor scored.
LEFT_OUT = frozenset({"K93G7SVV8E4", "OD8ZVJFGA95/L1"})


class Requests(Sequence[Item]):
    """The items of a run in the order they are asked, each built when it is needed: together they would fill the memory."""

    def __init__(self, store: Store, asked: Iterable[tuple[Record, str]]):
        self.store = store
        self.asked = list(asked)

    def __len__(self) -> int:
        return len(self.asked)

    @overload
    def __getitem__(self, n: int) -> Item: ...
    @overload
    def __getitem__(self, n: slice) -> Requests: ...
    def __getitem__(self, n):
        if isinstance(n, slice):
            return Requests(self.store, self.asked[n])
        return view.build(self.store, *self.asked[n])

    def __iter__(self) -> Iterator[Item]:
        return (self[n] for n in range(len(self)))


def shuffled(key: str) -> str:
    return hashlib.sha256(f"{SEED} {key}".encode()).hexdigest()


def _group(store: Store, c: Record) -> str:
    """The orders that must be asked side by side share it."""
    if c["checkout_id"] not in store.checkouts:
        return c["checkout_id"]
    line = c["line"]
    return f"{store.base_sku(line['sku'])} {line['unit_price']} {c['as_of'][:10]}"


def _place(store: Store, c: Record) -> tuple[str, str]:
    return shuffled(_group(store, c)), shuffled(c["checkout_id"])


def checkout_orders(store: Store) -> list[Record]:
    """All test orders in the order they are asked."""
    return sorted((c for name, c in store.checkouts.items() if name not in LEFT_OUT), key=lambda c: _place(store, c))


def past_orders(store: Store) -> list[Record]:
    """All past lines that Google rates, in the order they are asked."""
    return sorted((past_checkout(store, key) for key in store.past if "/".join(key) not in LEFT_OUT), key=lambda c: _place(store, c))


def requests(store: Store, *, past: bool = False, conditions: Sequence[str] | None = None, limit: int | None = None,
             tables_share: float | None = None) -> Requests:  # fmt: skip
    """`limit` keeps the first N orders, with all their conditions. Past orders are asked in `messy` only, unless told otherwise.
    `tables_share` asks only this share of the orders in `tables`, drawn by lot, twins together."""
    if unknown := set(conditions or ()) - set(view.CONDITIONS):
        raise SystemExit(f"unknown condition(s) {sorted(unknown)}; have {', '.join(view.CONDITIONS)}")
    wanted = conditions or (("messy",) if past else view.CONDITIONS)

    def of(c: Record) -> list[str]:
        drawn = tables_share is None or int(shuffled(f"tables {_group(store, c)}")[:8], 16) < tables_share * 2**32
        kinds = [k for k in view.conditions_of(store, c) if k in wanted and (drawn or k != "tables")]
        return sorted(kinds, key=lambda k: shuffled(f"{c['checkout_id']} {k}"))

    orders = past_orders(store) if past else checkout_orders(store)
    return Requests(store, ((c, k) for c in orders[:limit] for k in of(c)))


def evaluate(client, *, run_dir: Path | None = None, past: bool = False, conditions: Sequence[str] | None = None,
             limit: int | None = None, tables_share: float | None = None, store_dir: Path = STORE_DIR, name: str | None = None) -> Path:  # fmt: skip
    """Start a run, or continue the one in `run_dir`: with the settings it has, except that they may widen it.
    With a `name`, the folder is always the same, so the same call starts the run and continues it."""
    recipe: dict[str, Any] = {"past": past, "conditions": list(conditions) if conditions else None, "limit": limit, "tables_share": tables_share,
                              "store": None if store_dir == STORE_DIR else str(store_dir)}  # fmt: skip
    if run_dir is not None:
        old = read_meta(run_dir).get("recipe")
        if old is None:
            raise SystemExit(f"{run_dir} is not a run that can be continued")
        if past and not old["past"]:
            raise SystemExit(f"{run_dir} is not about past orders")
        recipe = old | {k: v for k, v in recipe.items() if v}
    else:
        run_dir = folder_of(client, name) if name else new_folder(client, "past" if past else "test")
    stream(client, requests(load_store(recipe["store"] or STORE_DIR), **{k: recipe.get(k) for k in SELECTION}), run_dir, recipe)
    return run_dir


def evaluate_all(client, *, name: str | None = None, pilot: Path | None = None, limit: int | None = None, tables_share: float | None = None,
                 store_dir: Path = STORE_DIR) -> list[Path]:  # fmt: skip
    """Test and past orders in one mixed run, each into its own folder. The same call starts it and continues it.
    Answers of the `pilot` count for the past orders."""
    store, parts = load_store(store_dir), []
    for past in (False, True):
        recipe = {"past": past, "conditions": None, "limit": limit, "tables_share": None if past else tables_share,
                  "store": None if store_dir == STORE_DIR else str(store_dir)}  # fmt: skip
        out = folder_of(client, f"{name + '-' if name else ''}{'past' if past else 'test'}")
        parts.append(Part(requests(store, **{k: recipe[k] for k in SELECTION}), out, recipe, reuse=pilot if past else None))
    stream_together(client, parts, mixed([part.items for part in parts]))
    return [part.out for part in parts]


def mixed(parts: Sequence[Requests]) -> list[tuple[int, int]]:
    """(part, item) by the place of the order, which is as good as random and the same every time."""
    places = [{c["checkout_id"]: _place(items.store, c) for c, _ in items.asked} for items in parts]
    return sorted(((p, n) for p, items in enumerate(parts) for n in range(len(items))), key=lambda one: (*places[one[0]][parts[one[0]].asked[one[1]][0]["checkout_id"]], one[1]))


def order_of(store: Store, name: str) -> Record:
    """A test order by its checkout ID, or a past line as "order_id/line_id"."""
    if name in store.checkouts:
        return store.checkouts[name]
    key = tuple(name.split("/"))
    if key in store.lines:
        return past_checkout(store, key)
    raise SystemExit(f"no test order and no order line is called {name!r}")


def expected_tokens(item: Item) -> int:
    """Without the safety margin of `estimate_tokens`."""
    estimate = estimate_tokens(item.request(""))
    images = sum(IMAGE_TOKENS[b["resolution"]] for b in item.input if b["type"] == "image") if isinstance(item.input, list) else 0
    return round((estimate - images) / SAFETY) + images


def plan(items: Iterable[Item]) -> dict[str, dict[str, int]]:
    """What the requests would cost, by set and condition. Sends nothing and assumes that nothing is in the cache."""
    out: dict[str, dict[str, int]] = {}
    for item in items:
        name = f"{item.meta['set']} {item.meta['condition']}"
        row = out.setdefault(name, dict.fromkeys(("requests", "photos", "tokens", "largest", "shortened", "too_big"), 0))
        tokens = expected_tokens(item)
        row["requests"] += 1
        row["photos"] += item.meta["photos"]
        row["tokens"] += tokens
        row["largest"] = max(row["largest"], tokens)
        row["shortened"] += item.meta["order_lines_left_out"] > 0
        row["too_big"] += estimate_tokens(item.request("")) > Limits().tpm
    return out
