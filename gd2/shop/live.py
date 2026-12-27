"""Which requests a run sends, and in what order. Built from the store alone.

All conditions of one order are asked together, as separate requests. Orders of the same product at the same price on the same day,
which is what twins are, come next to each other. Those groups are shuffled in a fixed way, so that any first part of a run is a fair sample.
"""

from __future__ import annotations

import hashlib
from collections.abc import Iterable, Iterator, Sequence
from pathlib import Path
from typing import Any, overload

from ..client import SAFETY, estimate_tokens
from ..quota import Limits
from ..run import new_folder, read_meta, stream
from ..schema import IMAGE_TOKENS, Item
from . import view
from .store import STORE_DIR, Record, Store, load_store, past_checkout

SEED = "messy-1"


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


def checkout_orders(store: Store) -> list[Record]:
    """All test orders in the order they are asked."""

    def place(c: Record) -> tuple[str, str]:
        line = c["line"]
        return shuffled(f"{store.base_sku(line['sku'])} {line['unit_price']} {c['as_of'][:10]}"), shuffled(c["checkout_id"])

    return sorted(store.checkouts.values(), key=place)


def past_orders(store: Store) -> list[Record]:
    """All past lines that Google rates, in the order they are asked."""
    return [past_checkout(store, key) for key in sorted(store.past, key=lambda key: shuffled("/".join(key)))]


def requests(store: Store, *, past: bool = False, conditions: Sequence[str] | None = None, limit: int | None = None) -> Requests:
    """`limit` keeps the first N orders, with all their conditions. Past orders are only asked in `messy`."""
    if unknown := set(conditions or ()) - set(view.CONDITIONS):
        raise SystemExit(f"unknown condition(s) {sorted(unknown)}; have {', '.join(view.CONDITIONS)}")
    if past:
        if set(conditions or ()) - {"messy"}:
            raise SystemExit("past orders are only asked in the condition messy")
        return Requests(store, ((c, "messy") for c in past_orders(store)[:limit]))
    wanted = conditions or view.CONDITIONS
    return Requests(store, ((c, k) for c in checkout_orders(store)[:limit] for k in view.conditions_of(store, c) if k in wanted))


def evaluate(client, *, run_dir: Path | None = None, past: bool = False, conditions: Sequence[str] | None = None,
             limit: int | None = None, store_dir: Path = STORE_DIR) -> Path:  # fmt: skip
    """Start a run, or continue the one in `run_dir`: with the settings it has, except that `limit` and `conditions` may widen it."""
    recipe: dict[str, Any] = {"past": past, "conditions": list(conditions) if conditions else None, "limit": limit,
                              "store": None if store_dir == STORE_DIR else str(store_dir)}  # fmt: skip
    if run_dir is not None:
        old = read_meta(run_dir).get("recipe")
        if old is None:
            raise SystemExit(f"{run_dir} is not a run that can be continued")
        if past and not old["past"]:
            raise SystemExit(f"{run_dir} is not about past orders")
        recipe = old | {k: v for k, v in recipe.items() if v}
    else:
        run_dir = new_folder(client, "past" if past else "test")
    selection = {k: recipe[k] for k in ("past", "conditions", "limit")}
    stream(client, requests(load_store(recipe["store"] or STORE_DIR), **selection), run_dir, recipe)
    return run_dir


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
