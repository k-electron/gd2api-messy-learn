"""gd2 plan | run | status | pilot | show | report | watch | quota"""

from __future__ import annotations

import argparse
import importlib
import json
import re
import time
from pathlib import Path

from .client import ApiError, AuthError, Client
from .quota import Limits, Quota, QuotaExceeded
from .run import read_meta, sent_lately
from .schema import RUNS_DIR
from .shop import live, view
from .shop.store import STORE_DIR, load_store


def cmd_plan(args):
    store = load_store(args.store)
    sets = [args.past] if args.past or (args.condition and not args.all) else [False, True]
    rows = {}
    for past in sets:
        rows |= live.plan(live.requests(store, past=past, conditions=args.condition, limit=args.limit, tables_share=args.tables_share))
    print(f"{'':<16}{'requests':>9}{'photos':>8}{'tokens':>13}{'mean':>8}{'largest':>9}{'days':>7}")
    total = dict.fromkeys(("requests", "photos", "tokens", "largest", "shortened", "too_big"), 0)
    for name, row in rows.items():
        _plan_row(name, row)
        total = {k: max(total[k], row[k]) if k == "largest" else total[k] + row[k] for k in total}
    _plan_row("total", total)
    limits = Limits()
    print(f"Days at our caps of {limits.rpd:,} requests a day and {limits.tpm:,} tokens a minute. Tokens are expected values, not measured.")
    if total["shortened"]:
        print(f"{total['shortened']} requests leave out their oldest order lines to stay under {view.TOKEN_LIMIT:,} estimated tokens.")
    if total["too_big"]:
        print(f"{total['too_big']} requests are too big to be sent at all.")


def _plan_row(name, row):
    mean = row["tokens"] // max(1, row["requests"])
    print(f"{name:<16}{row['requests']:>9,}{row['photos']:>8,}{row['tokens']:>13,}{mean:>8,}{row['largest']:>9,}"
          f"{Limits().days(row['requests'], row['tokens']):>7.1f}")  # fmt: skip


def cmd_run(args):
    if args.mock:
        from .mock import mock_client

        client = mock_client(wait=args.wait)
    else:
        client = Client(Quota(wait=args.wait))
        if missing := client.quota.recall(sent_lately(RUNS_DIR)):
            print(f"{missing:,} of today's requests were not in this machine's ledger and are counted again, from the run folders.")
    if args.all:
        if args.past or args.condition or args.run_dir:
            raise SystemExit("--all is about all orders in all conditions, so it goes without --past, --condition and --run-dir")
        folders = live.evaluate_all(client, name=args.name, pilot=args.pilot, limit=args.limit, tables_share=args.tables_share, store_dir=args.store)
    elif args.pilot:
        raise SystemExit("--pilot goes with --all")
    else:
        folders = [live.evaluate(client, run_dir=args.run_dir, past=args.past, conditions=args.condition, limit=args.limit,
                                 tables_share=args.tables_share, store_dir=args.store, name=args.name)]  # fmt: skip
    print()
    for folder in folders:
        _status(folder)


def cmd_status(args):
    folders = [args.run_dir] if args.run_dir else sorted(RUNS_DIR.glob("*/"), key=lambda p: p.name.split("-", 2)[-1])
    if not folders:
        print("no runs yet")
    for folder in folders:
        _status(folder)


def _status(folder: Path):
    m = read_meta(folder)
    if "recipe" not in m:
        return print(f"{folder}: not a run")
    settled = m["answered"] + m["blocked"]
    state = "finished" if m["finished"] else f"stopped: {m['stopped_early']}" if m["stopped_early"] else "running, or killed"
    print(f"{folder.name}{'  MOCK, made-up answers' if m['mock'] else ''}")
    print(f"  {settled:,} of {m['planned_items']:,} settled ({m['answered']:,} answered, {m['blocked']} blocked, {m['errors']} failed); {state}")
    by = ", ".join(f"{k} {n:,}" for k, n in m["input_tokens_by_modality"].items())
    print(f"  {m['requests_sent']:,} requests sent, {m['answers_from_cache']:,} answers from the cache, {m['input_tokens']:,} input tokens"
          f"{f' ({by})' if by else ''}")  # fmt: skip
    if m["updated"]:
        print(f"  last answer {(time.time() - m['updated']) / 60:,.0f} minutes ago")
    left, paid = m["planned_items"] - settled, settled - m["answers_from_cache"]
    if left and paid > 0:
        print(f"  about {Limits().days(left, left * m['input_tokens'] / paid):.1f} days to go")


def cmd_show(args):
    store = load_store(args.store)
    order = live.order_of(store, args.order)
    if args.condition not in view.conditions_of(store, order):
        raise SystemExit(f"{args.order} has no photo, so it is not asked in the condition {args.condition}")
    item = view.build(store, order, args.condition)
    print(f"{item.id}  {json.dumps(item.meta)}\nabout {live.expected_tokens(item):,} tokens\n\n{view.readable(item)}")


def cmd_pilot(args):
    importlib.import_module("gd2.pilot").show(args.run_dir)


def _scoring(name):
    """`gd2 report` and `gd2 watch` read the hidden truth. Their code is loaded only when they are called, never by a command that asks."""
    return lambda args: getattr(importlib.import_module("gd2.scoring"), name)(args)


def cmd_quota(args):
    print(json.dumps(Quota().usage(), indent=2))
    print("Counts only requests sent from this machine. Google counts per project.")


def _positive(text):
    if not text.isdecimal() or int(text) < 1:
        raise argparse.ArgumentTypeError(f"not a positive number: {text!r}")
    return int(text)


def _share(text):
    if not re.fullmatch(r"0?\.\d+|1(\.0+)?", text) or not float(text):
        raise argparse.ArgumentTypeError(f"not a share between 0 and 1: {text!r}")
    return float(text)


def _seconds(text):
    if not (found := re.fullmatch(r"([1-9]\d*)([smh])", text)):
        raise argparse.ArgumentTypeError(f"not a time such as 90s, 15m or 1h: {text!r}")
    return int(found[1]) * {"s": 1, "m": 60, "h": 3600}[found[2]]


def main(argv=None):
    p = argparse.ArgumentParser(prog="gd2", description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)

    def add(name, fn, help, *, store=False, choose=False):
        s = sub.add_parser(name, help=help)
        s.set_defaults(fn=fn)
        if store:
            s.add_argument("--store", type=Path, default=STORE_DIR, help="store directory (default: data/store)")
        if choose:
            s.add_argument("--past", action="store_true", help="the past orders that GBM + Google learns from, instead of the test orders")
            s.add_argument("--condition", action="append", choices=view.CONDITIONS, help="repeatable (default: all)")
            s.add_argument("--limit", type=_positive, help="only the first N orders")
            s.add_argument("--all", action="store_true", help="test and past orders mixed, each into its own folder")
            s.add_argument("--tables-share", type=_share, help="ask only this share of the test orders in the condition tables, such as 0.3")
        return s

    add("plan", cmd_plan, "what the runs would cost; sends nothing", store=True, choose=True)
    s = add("run", cmd_run, "ask Google, or continue a run", store=True, choose=True)
    s.add_argument("--mock", action="store_true", help="offline, made-up answers")
    s.add_argument("--wait", action="store_true", help="at the daily cap, wait for the reset at midnight Pacific and go on")
    s.add_argument("--run-dir", type=Path, help="continue this run")
    s.add_argument("--name", help="a fixed folder, live-NAME, so that the same command starts the run and continues it")
    s.add_argument("--pilot", type=Path, help="with --all: a run on past orders whose answers count here too")
    s = add("pilot", cmd_pilot, "what a pilot run shows: errors, tokens, spread, agreement of the conditions")
    s.add_argument("--run-dir", type=Path, required=True)
    s = add("status", cmd_status, "how far the runs are")
    s.add_argument("--run-dir", type=Path)
    s = add("show", cmd_show, "print one request", store=True)
    s.add_argument("order", help="checkout ID, or order_id/line_id for a past order")
    s.add_argument("--condition", choices=view.CONDITIONS, default="messy")
    for name, fn, help in (("report", _scoring("report"), "score a run, finished or not, into its report.md and report.json"),
                           ("watch", _scoring("watch"), "score a running run again and again, for a web page")):  # fmt: skip
        s = add(name, fn, help)
        s.add_argument("--run-dir", type=Path, required=True, help="the run on the test orders")
        s.add_argument("--past-run", type=Path, help="the run on past orders, from which GBM + Google learns")
    s.add_argument("--every", type=_seconds, default="15m", help="time between reports, such as 90s, 15m or 1h (default: %(default)s)")
    s.add_argument("--to", type=Path, required=True, help="folder that gets the report as results.json")
    s.add_argument("--once", action="store_true", help="only once")
    add("quota", cmd_quota, "usage so far on this machine")

    args = p.parse_args(argv)
    try:
        args.fn(args)
    except (ApiError, AuthError, QuotaExceeded) as e:
        raise SystemExit(f"{type(e).__name__}: {e}")
    except KeyboardInterrupt:
        raise SystemExit(130) from None
