"""The commands `gd2 report` and `gd2 watch`. They read the hidden truth, so nothing on the asking side may import this module."""

from __future__ import annotations

import time

from .shop.score import NothingYet, publish, write_report


def report(args):
    scored = write_report(args.run_dir, args.past_run)
    if scored["notice"]:
        print(scored["notice"])
    print("\n".join(f"{v['id']:<3} {v['verdict'].replace('_', ' '):<12} {v['question']}" for v in scored["verdicts"]))
    print(args.run_dir / "report.md")
    return scored


def watch(args):
    """Until the run is complete. A folder without enough answers yet is tried again later."""
    while True:
        done = False
        try:
            done = not report(args)["provisional"]
            print(f"{time.strftime('%H:%M')} {publish(args.run_dir, args.to)}", flush=True)
        except NothingYet as e:
            if args.once:
                raise
            print(e, flush=True)
        if done or args.once:
            return
        time.sleep(args.every)
