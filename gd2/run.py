"""Send items through the client and save each answer the moment it arrives.

A run may take days, so its folder can be picked up again after any kind of stop. It holds

    results.jsonl  one `Result` per line, in the order they arrived; a failed request may be followed by a later answer.
                   Goes on in results-002.jsonl and so on, so that no file gets too large for GitHub
    meta.json      what was asked, how far it got, tokens spent

Read them with `load_run`.
"""

from __future__ import annotations

import fcntl
import json
import os
import signal
import threading
import time
from collections import Counter
from collections.abc import Iterator, Sequence
from concurrent.futures import ThreadPoolExecutor, as_completed
from contextlib import contextmanager
from dataclasses import asdict, dataclass, replace
from itertools import count
from pathlib import Path
from typing import Any

from .client import AuthError, cache_key
from .quota import QuotaExceeded
from .schema import RUNS_DIR, Item, Result

FAILURES_IN_A_ROW = 20  # an outage: stop, instead of spending the day's requests on it
# With --wait, an outage is waited out instead: 5 minutes, then 10, up to an hour each, about a day in all.
PAUSE_S, LONGEST_PAUSE_S, MAX_PAUSES = 300.0, 3600.0, 26
WORKERS = 16  # few are ever sending: the others wait, so that there is one of the right size for the room left in a minute
PART_BYTES = 10_000_000
MAX_PASSES = 5  # failed requests are asked again at the end, as long as that helps


class Outage(Exception):
    """Many requests failed in a row."""


def folder_of(client, name: str) -> Path:
    return RUNS_DIR / f"{'mock' if client.mock else 'live'}-{name}"


def new_folder(client, name: str) -> Path:
    return folder_of(client, f"{name}-{time.strftime('%Y%m%d-%H%M%S', time.gmtime())}")


def write_atomic(path: Path, text: str) -> None:
    """Readers see the old file or the new one, never a part."""
    tmp = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    tmp.write_text(text, encoding="utf-8")
    os.replace(tmp, path)


def answered(r: Result) -> bool:
    return bool(r.response) and not r.error


def read_meta(run_dir: Path) -> dict[str, Any]:
    path = run_dir / "meta.json"
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def read_answers(path: Path) -> list[Result]:
    """Every line so far. The last one may be cut off, because its writer was killed or is still writing."""
    lines = path.read_bytes().split(b"\n") if path.exists() else []
    out = []
    for n, line in enumerate(lines, 1):
        if not line.strip():
            continue
        try:
            out.append(Result(**json.loads(line)))
        except ValueError:
            if n < len(lines):
                raise ValueError(f"{path}: line {n} is damaged") from None
    return out


def parts_of(run_dir: Path) -> list[Path]:
    return [p for p in (run_dir / "results.jsonl", *sorted(run_dir.glob("results-*.jsonl"))) if p.exists()]


def read_all(run_dir: Path) -> list[Result]:
    return [r for part in parts_of(run_dir) for r in read_answers(part)]


def sent_lately(runs: Path) -> list[tuple[float, int]]:
    """(time, tokens) of the live requests in all run folders, for `Quota.recall`."""
    return [(r.ts, ((r.response or {}).get("usage") or {}).get("total_input_tokens") or 0)
            for folder in sorted(runs.glob("live-*/")) for r in read_all(folder) if not r.cached]  # fmt: skip


def load_run(run_dir: Path) -> tuple[dict[str, Any], dict[str, Result]]:
    """(meta, the result of each item by its ID), finished or not. An answer replaces an earlier failure."""
    results: dict[str, Result] = {}
    for r in read_all(Path(run_dir)):
        if answered(r) or r.item_id not in results:
            results[r.item_id] = r
    return read_meta(Path(run_dir)), results


@dataclass
class Part:
    """What one folder is to hold. `reuse` is an earlier run whose answers count here too, where the request is still the same."""

    items: Sequence[Item]
    out: Path
    recipe: dict[str, Any]
    reuse: Path | None = None


class Streak:
    """Failures in a row, over all folders of a run."""

    def __init__(self, quota) -> None:
        self.quota, self.lock = quota, threading.Lock()
        self.failed = self.pauses = 0

    def note(self, r: Result) -> None:
        with self.lock:
            if answered(r):
                self.failed = self.pauses = 0
            elif not r.blocked and r.status not in (400, 413):  # which are about that one request
                self.failed += 1
            if self.failed >= FAILURES_IN_A_ROW:
                self._outage(r)

    def _outage(self, r: Result) -> None:
        if not self.quota.wait or self.pauses >= MAX_PAUSES:
            raise Outage(f"{self.failed} requests failed in a row, the last with: {r.error}")
        pause = min(LONGEST_PAUSE_S, PAUSE_S * 2**self.pauses)
        print(f"  {self.failed} requests failed in a row, the last with: {r.error}. Pausing {pause / 60:.0f} minutes", flush=True)
        self.quota.block_until(self.quota.clock() + pause)
        self.pauses += 1
        self.failed = 0


class Journal:
    """The only writer of a run folder: appends each result to results.jsonl and keeps meta.json current."""

    def __init__(self, out: Path, client, items: Sequence[Item], recipe: dict[str, Any]):
        self.out, self.client = out, client
        keys: dict[str, str] = {}
        for item in items:
            if keys.setdefault(item.id, key := cache_key(item.request(client.model))) != key:
                raise ValueError(f"two items are called {item.id}")
        self.ids = list(keys)
        if len(self.ids) < len(items):
            raise ValueError("an item is listed twice")

        out.mkdir(parents=True, exist_ok=True)
        self.first = (out / "results.jsonl").open("a+b")
        try:
            fcntl.flock(self.first, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except OSError:
            raise SystemExit(f"another process is writing to {out}") from None
        self.parts = len(parts_of(out))
        self.file = parts_of(out)[-1].open("a+b")
        self._mend()
        old, before = read_meta(out), read_all(out)
        # New items may join a run, for instance with a higher limit. What was already asked must still be asked, unchanged.
        if (old and old.get("mock") != client.mock) or any(keys.get(r.item_id) != r.request_key for r in before):
            raise SystemExit(
                f"{out} cannot be continued: some of its answers belong to other requests. The store, the code that words the "
                "requests, the selection, or --mock has changed since. Start a new run, or check out the commit it came from."
            )
        self.keys, self.lock, self.sent = keys, threading.Lock(), 0
        self.good: set[str] = set()
        self.blocked: set[str] = set()  # by a safety filter; asking again would not help
        self.bad: dict[str, int] = {}  # HTTP status of the last failure
        self.modalities: Counter[str] = Counter()
        self.meta = {
            "model": client.model, "mock": client.mock, "started": time.time(), "updated": None, "finished": None,
            "planned_items": len(items), "answered": 0, "blocked": 0, "errors": 0, "stopped_early": None,
            "requests_sent": 0, "answers_from_cache": 0, "input_tokens": 0, "input_tokens_by_modality": {}, "recipe": recipe,
        } | {k: old[k] for k in ("started", "updated", "finished") if k in old}  # fmt: skip
        sent = 0
        for r in before:
            self._count(r)
            sent += not r.cached
        self.sent_earlier = max(sent, old.get("requests_sent", 0))  # meta.json may be a moment older

    def close(self) -> None:
        self.file.close()
        self.first.close()

    def reuse(self, run_dir: Path) -> None:
        """Take over the answers of another run, marked as from the cache: they were paid for there."""
        meta, results = load_run(run_dir)
        if not results or meta.get("mock") != self.client.mock:
            raise SystemExit(f"{run_dir} holds no answers that could be used here")
        known = [r for r in results.values() if answered(r) and r.item_id in self.keys]
        fit = [r for r in known if r.request_key == self.keys[r.item_id]]
        for r in fit:
            if r.item_id not in self.settled:
                self.add(replace(r, cached=True))
        print(f"{self.out}: {len(fit)} answers are those of {run_dir}" + (f"; {len(known) - len(fit)} others there belong to another wording" if len(fit) < len(known) else ""))

    def count_send(self) -> None:
        with self.lock:
            self.sent += 1

    @property
    def settled(self) -> set[str]:
        return self.good | self.blocked

    def _mend(self) -> None:
        """Give the file a clean end, so that the next line starts on its own."""
        self.file.seek(0)
        data = self.file.read()
        whole = data.rfind(b"\n") + 1
        if whole < len(data):
            try:
                json.loads(data[whole:])
                self.file.write(b"\n")
            except ValueError:
                self.file.truncate(whole)
            self.file.flush()

    def _count(self, r: Result) -> None:
        if answered(r):
            self.good.add(r.item_id)
        elif r.blocked:
            self.blocked.add(r.item_id)
        else:
            self.bad[r.item_id] = r.status
        if r.item_id in self.good or r.item_id in self.blocked:
            self.bad.pop(r.item_id, None)
        self.meta["answers_from_cache"] += r.cached
        if not r.cached:
            usage = (r.response or {}).get("usage") or {}
            self.meta["input_tokens"] += usage.get("total_input_tokens") or 0
            for part in usage.get("input_tokens_by_modality") or ():
                self.modalities[part.get("modality")] += part.get("tokens") or 0

    def add(self, r: Result) -> None:
        with self.lock:
            if self.file.tell() >= PART_BYTES:
                self.file.close()
                self.parts += 1
                self.file = (self.out / f"results-{self.parts:03}.jsonl").open("a+b")
            self.file.write(json.dumps(asdict(r), ensure_ascii=False).encode() + b"\n")
            self.file.flush()
            self._count(r)
            self.meta["updated"] = max(self.meta["updated"] or 0, r.ts if r.cached else time.time()) or None
            self.save()

    def save(self, **more: Any) -> None:
        self.meta |= {
            "answered": len(self.good), "blocked": len(self.blocked), "errors": len(self.bad),
            "requests_sent": self.sent_earlier + self.sent,
            "input_tokens_by_modality": dict(self.modalities), **more,
        }  # fmt: skip
        write_atomic(self.out / "meta.json", json.dumps(self.meta, indent=2) + "\n")


def _ask_all(client, todo: list[tuple[Journal, Sequence[Item], int]], streak: Streak, workers: int, before: int) -> BaseException | None:
    """Ask in order. The thread that gets a result also saves it. Returns what stopped it, if anything."""

    def one(journal: Journal, items: Sequence[Item], n: int) -> None:
        r = client.ask(items[n], on_send=journal.count_send)
        journal.add(r)
        streak.note(r)

    failure: BaseException | None = None
    pool = ThreadPoolExecutor(workers)
    futures = [pool.submit(one, *task) for task in todo]
    try:
        for done, future in enumerate(as_completed(futures), 1):
            future.result()
            if done % 50 == 0 or done == len(futures):
                print(f"  {before + done}/{before + len(futures)}", flush=True)
    except BaseException as e:  # Ctrl-C too: never keep sending after a stop
        failure = e
        client.quota.stop()  # requests that wait for their turn, perhaps until tomorrow, are given up
    # Requests already in flight finish during the shutdown, and their answers are saved.
    pool.shutdown(wait=True, cancel_futures=True)
    return failure


@contextmanager
def _sigterm_as_interrupt() -> Iterator[None]:
    if threading.current_thread() is not threading.main_thread():
        yield
        return

    def stop(*_: Any) -> None:
        raise KeyboardInterrupt("SIGTERM")

    before = signal.signal(signal.SIGTERM, stop)
    try:
        yield
    finally:
        signal.signal(signal.SIGTERM, before)


def stream(client, items: Sequence[Item], out: Path, recipe: dict[str, Any], *, workers: int = WORKERS) -> None:
    """`stream_together` for a single folder."""
    stream_together(client, [Part(items, out, recipe)], workers=workers)


def stream_together(client, parts: Sequence[Part], order: Sequence[tuple[int, int]] | None = None, *, workers: int = WORKERS) -> None:
    """Ask for every item that its folder holds no answer to yet, retrying the failed ones.

    `order` lists (part, item) as they are to be asked; default: one part after the other. Items may be built on demand: each is used once
    to check the folder and once to ask. The recipe goes into meta.json and must be enough to build the same items again. Raises
    KeyboardInterrupt when stopped by hand or by SIGTERM; other stops are recorded in meta.json and printed. The client cannot be used
    again after a stop.
    """
    order = [(p, n) for p, part in enumerate(parts) for n in range(len(part.items))] if order is None else order
    journals: list[Journal] = []
    with _sigterm_as_interrupt():
        try:
            for part in parts:
                journals.append(Journal(part.out, client, part.items, part.recipe))
                if part.reuse:
                    journals[-1].reuse(part.reuse)
            failure = _stream(client, parts, journals, order, workers)
        finally:
            for journal in journals:
                journal.close()
    if failure and not isinstance(failure, (AuthError, QuotaExceeded, Outage)):
        raise failure


def _stream(client, parts: Sequence[Part], journals: list[Journal], order: Sequence[tuple[int, int]], workers: int) -> BaseException | None:
    active = [j for j in journals if not (len(j.settled) == len(j.ids) and j.meta["finished"])]
    if not active:
        return print(f"Nothing left to ask: {', '.join(str(j.out) for j in journals)} complete.")
    for j in active:
        j.save(finished=None, stopped_early=None)
        print(f"{j.out}: {len(j.settled)} of {len(j.ids)} settled, {len(j.ids) - len(j.settled)} to go", flush=True)
    streak = Streak(client.quota)
    for n_pass in count(1):
        settled = [j.settled for j in journals]
        todo = [(journals[p], parts[p].items, n) for p, n in order if journals[p].ids[n] not in settled[p]]
        before = sum(map(len, settled))
        failure = _ask_all(client, todo, streak, workers, before)
        again = any(status not in (400, 413) for j in active for status in j.bad.values())
        useless = sum(len(j.settled) for j in journals) == before or n_pass >= MAX_PASSES
        if failure or not again or (useless and not streak.pauses):  # in the middle of an outage, go on
            break
    reason = f"{type(failure).__name__}: {failure}" if failure else None
    for j in active:
        complete = not failure or len(j.settled) == len(j.ids)
        j.save(finished=time.time() if complete else None, stopped_early=None if complete else reason)
    good, bad, blocked = (sum(len(getattr(j, k)) for j in journals) for k in ("good", "bad", "blocked"))
    if failure:
        print(f"\nSTOPPED EARLY with {good}/{len(order)} answered. {reason}\nTo continue: {_continue(client, journals)}")
    elif bad:
        print(f"{bad} requests failed. To ask them again: {_continue(client, journals)}")
    if blocked:
        print(f"{blocked} requests were blocked by a safety filter and have no answer.")
    return failure


def _continue(client, journals: list[Journal]) -> str:
    if len(journals) > 1:
        return "give the same command again"
    return f"gd2 run --run-dir {journals[0].out}{' --mock' if client.mock else ''}{' --wait' if client.quota.wait else ''}"
