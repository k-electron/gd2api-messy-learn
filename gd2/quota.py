"""Free-tier guard: a ledger of every request sent from this machine.

It can only count what goes through it. Google counts per project, so requests sent from
another machine or tool on the same project are invisible here.
"""

from __future__ import annotations

import sqlite3
import threading
import time
from contextlib import closing
from dataclasses import asdict, dataclass, field
from datetime import datetime, timedelta
from pathlib import Path
from typing import Callable
from zoneinfo import ZoneInfo

from .schema import STATE_DIR

PUBLISHED_RPM = 200
PUBLISHED_TPM = 50_000
PUBLISHED_RPD = 10_000

PACIFIC = ZoneInfo("America/Los_Angeles")  # Google resets the daily count at midnight here

# A request counts from its reservation until this long after its answer arrived. It reached Google in between, so
# no 60 seconds at Google, however aligned, hold more than our cap.
WINDOW_S = 60.5
# Of several waiting requests, the largest that fits goes first, so that little room stays empty. Nobody is overtaken for longer than this.
PATIENCE_S = 300.0
# One 429 is waited out. Each further one within this time also lowers the pace by a tenth, down to a half.
SLOW_FOR_S = 1800.0
SAME_429_S = 10.0  # several requests in flight are refused together: that counts once
# After a 429 only one request at a time is tried, this long after the one before, until there is an answer again.
PROBE_EVERY_S = SAME_429_S + 1
# Estimates are often settled downwards while we wait, so look again at least this often.
MAX_NAP_S = 5.0
LONG_NAP_S = 60.0  # when waiting for the next day
# A block longer than this raises instead of sleeping, unless we were told to wait.
MAX_BLOCK_WAIT_S = 300.0
RESET_MARGIN_S = 120.0  # our clock and Google's may differ


class QuotaExceeded(Exception):
    """Waiting a minute will not help: the daily cap is reached."""


class TooBig(Exception):
    """One request that can never fit into a minute."""


class Stopped(Exception):
    """`Quota.stop` was called while a request waited for its turn."""


@dataclass(frozen=True)
class Limits:
    """Our own caps: 95% of the published free tier (the owner's choice), to absorb estimate and timing errors."""

    rpm: int = PUBLISHED_RPM * 95 // 100
    tpm: int = PUBLISHED_TPM * 95 // 100
    rpd: int = PUBLISHED_RPD * 95 // 100

    def __post_init__(self) -> None:
        published = {"rpm": PUBLISHED_RPM, "tpm": PUBLISHED_TPM, "rpd": PUBLISHED_RPD}
        for name, cap in published.items():
            if not 1 <= getattr(self, name) <= cap:
                raise ValueError(f"{name} must be between 1 and the free-tier limit {cap}")

    def days(self, requests: float, tokens: float) -> float:
        """How long a run takes at these caps, at best."""
        minutes = max(requests / self.rpm, tokens / self.tpm) * WINDOW_S / 60
        return max(requests / self.rpd, minutes / (24 * 60))


def day_start(ts: float) -> float:
    """Timestamp of the Pacific midnight at or before `ts`."""
    return _midnight(datetime.fromtimestamp(ts, PACIFIC))


def next_reset(ts: float) -> float:
    """Timestamp of the next Pacific midnight. DST days last 23 or 25 hours."""
    return _midnight(datetime.fromtimestamp(ts, PACIFIC) + timedelta(days=1))


def _midnight(day: datetime) -> float:
    return datetime(day.year, day.month, day.day, tzinfo=PACIFIC).timestamp()


def _pacific(ts: float) -> str:
    return datetime.fromtimestamp(ts, PACIFIC).strftime("%Y-%m-%d %H:%M %Z")


@dataclass(eq=False)
class _Waiting:
    tokens: int
    since: float
    request_id: int | None = None  # set once it may be sent
    wake: threading.Event = field(default_factory=threading.Event)


class Quota:
    """`wait`: when a day's cap is reached, wait for the next day instead of raising QuotaExceeded."""

    def __init__(
        self,
        path: Path = STATE_DIR / "quota.sqlite",
        limits: Limits = Limits(),
        clock: Callable[[], float] = time.time,
        sleep: Callable[[float], object] | None = None,
        wait: bool = False,
    ):
        self.path = Path(path)
        self.limits = limits
        self.clock = clock
        self._stopped = threading.Event()
        self.sleep = sleep or self._stopped.wait  # so that `stop` ends a sleep of any length
        self.wait = wait
        self._turn = threading.Lock()
        self._queue: list[_Waiting] = []
        self._real_time = sleep is None
        self._announced = 0.0
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with closing(self._connect()) as db:
            db.execute(
                "CREATE TABLE IF NOT EXISTS requests"
                " (id INTEGER PRIMARY KEY AUTOINCREMENT, ts REAL NOT NULL, tokens INTEGER NOT NULL)"
            )
            db.execute("CREATE INDEX IF NOT EXISTS requests_ts ON requests (ts)")
            db.execute("CREATE TABLE IF NOT EXISTS blocks (until REAL NOT NULL)")
            db.execute("CREATE TABLE IF NOT EXISTS refusals (ts REAL NOT NULL)")
            db.execute("CREATE TABLE IF NOT EXISTS last_answer (id INTEGER PRIMARY KEY CHECK (id = 1), ts REAL NOT NULL)")

    def reserve(self, est_tokens: int) -> int:
        """Record one request, first sleeping until it fits. Call it before every send."""
        if est_tokens < 0:
            raise ValueError("est_tokens must not be negative")
        if est_tokens > self.limits.tpm:
            raise TooBig(
                f"one request of ~{est_tokens:,} tokens exceeds the budget of {self.limits.tpm:,} tokens per minute"
            )
        me = _Waiting(est_tokens, self.clock())
        with self._turn:
            self._queue.append(me)
        try:
            while True:
                with self._turn:
                    if self._stopped.is_set():
                        raise Stopped("not sent: the run was stopped")
                    if me.request_id is None:
                        wait = self._let_go()
                    if me.request_id is not None:
                        return me.request_id
                    if wait > MAX_BLOCK_WAIT_S:
                        self._announce(self.clock() + wait)
                self._nap(me, min(wait, MAX_NAP_S if wait <= MAX_BLOCK_WAIT_S else LONG_NAP_S))
        finally:
            with self._turn:
                self._queue.remove(me)

    def _nap(self, me: _Waiting, seconds: float) -> None:
        """Until something may have changed for `me`, at most so long."""
        if self._real_time:
            me.wake.wait(seconds)
            me.wake.clear()
        else:
            self.sleep(seconds)

    def _wake_all(self) -> None:
        with self._turn:
            for one in self._queue:
                one.wake.set()

    def stop(self) -> None:
        """Send nothing more: every waiting or later `reserve` raises Stopped."""
        self._stopped.set()
        self._wake_all()

    def _announce(self, until: float) -> None:
        if abs(until - self._announced) > 1:
            self._announced = until
            print(f"  waiting until {_pacific(until)}", flush=True)

    def settle(self, request_id: int, actual_tokens: int | None = None) -> None:
        """The request is over: count it from now, with its real tokens if they are known. It is never refunded."""
        with closing(self._connect()) as db:
            db.execute("UPDATE requests SET ts = MAX(ts, ?), tokens = COALESCE(?, tokens) WHERE id = ?",
                       (self.clock(), actual_tokens, request_id))  # fmt: skip
            if actual_tokens is not None:
                db.execute("REPLACE INTO last_answer VALUES (1, ?)", (self.clock(),))
        self._wake_all()  # there may be more room now

    def refused(self) -> int:
        """Google said that we were too fast. Returns how many times in a row, by all processes together."""
        with closing(self._connect()) as db:
            now = self.clock()
            db.execute("BEGIN IMMEDIATE")
            if not db.execute("SELECT 1 FROM refusals WHERE ts > ?", (now - SAME_429_S,)).fetchone():
                db.execute("INSERT INTO refusals VALUES (?)", (now,))
            in_a_row = _refusals_in_a_row(db)
            db.execute("COMMIT")
            return max(1, in_a_row)

    def block_until(self, ts: float) -> None:
        """Make every process using this ledger wait until `ts`. Never shortens a block."""
        with closing(self._connect()) as db:
            db.execute("INSERT INTO blocks VALUES (?)", (ts,))

    def recall(self, sent: list[tuple[float, int]]) -> int:
        """Requests (time, tokens) that are known to have been sent. If the ledger was lost with its machine, today's missing ones
        are booked again. Returns how many."""
        with closing(self._connect()) as db:
            db.execute("BEGIN IMMEDIATE")
            today = day_start(self.clock())
            known = sorted(one for one in sent if one[0] >= today)
            missing = max(0, len(known) - _totals(db, today)[0])
            db.executemany("INSERT INTO requests (ts, tokens) VALUES (?, ?)", known[len(known) - missing :])
            db.execute("COMMIT")
            return missing

    def usage(self) -> dict:
        with closing(self._connect()) as db:
            now = self.clock()
            minute, day = (
                dict(zip(("requests", "tokens"), _totals(db, since)))
                for since in (now - WINDOW_S, day_start(now))
            )
            blocked, pace = _blocked_until(db), _pace(db, now)
        return {
            "minute": minute,
            "day": day,
            "limits": asdict(self.limits),
            "day_resets": _pacific(next_reset(now)),
            "blocked_until": _pacific(blocked) if blocked > now else None,
            "pace": pace,
        }

    def _connect(self) -> sqlite3.Connection:
        # One short-lived connection per operation keeps this safe across threads and forks.
        return sqlite3.connect(self.path, timeout=60, isolation_level=None)

    def _let_go(self) -> float:
        """Record every waiting request that fits now, the largest first. Returns the seconds until another one may fit."""
        with closing(self._connect()) as db:
            # Take the write lock before reading, so no other process can use the same room.
            # Closing the connection without COMMIT rolls back.
            db.execute("BEGIN IMMEDIATE")
            now = self.clock()
            sent_today = _totals(db, day_start(now))[0]
            if sent_today >= self.limits.rpd:
                if not self.wait:
                    raise QuotaExceeded(
                        f"daily budget of {self.limits.rpd:,} requests is used up; "
                        f"resets {_pacific(next_reset(now))}"
                    )
                if _blocked_until(db) < next_reset(now):
                    db.execute("INSERT INTO blocks VALUES (?)", (next_reset(now) + RESET_MARGIN_S,))
                    db.execute("COMMIT")
                return _blocked_until(db) - now
            wait = _blocked_until(db) - now
            if wait > MAX_BLOCK_WAIT_S and not self.wait:
                raise QuotaExceeded(f"told to stop until {_pacific(now + wait)}")
            if wait > 0:
                return wait

            window = db.execute("SELECT ts, tokens FROM requests WHERE ts > ? ORDER BY ts", (now - WINDOW_S,)).fetchall()
            pace, probing = _pace(db, now), _refusals_in_a_row(db) > 0
            if probing and window and (wait := window[-1][0] + PROBE_EVERY_S - now) > 0:
                return wait
            waiting = [one for one in self._queue if one.request_id is None]
            if now - waiting[0].since >= PATIENCE_S:
                waiting = waiting[:1]
            fits, waits = [], []
            for one in sorted(waiting, key=lambda one: -one.tokens):
                wait = self._window_wait(window, now, one.tokens, pace)
                if wait > 0:
                    waits.append(wait)
                elif sent_today + len(fits) < self.limits.rpd:
                    cur = db.execute("INSERT INTO requests (ts, tokens) VALUES (?, ?)", (now, one.tokens))
                    fits.append((one, cur.lastrowid))
                    window.append((now, one.tokens))
                    if probing:
                        break
            if fits:
                db.execute("DELETE FROM requests WHERE ts < ?", (now - 7 * 86400,))
                db.execute("COMMIT")
            for one, request_id in fits:
                one.request_id = request_id
                one.wake.set()
            return min(waits, default=0.1)

    def _window_wait(self, window: list[tuple[float, int]], now: float, est_tokens: int, pace: float) -> float:
        """Seconds until enough old requests leave the window for this one to fit."""
        requests = len(window)
        tokens = sum(used for _, used in window)
        wait = 0.0
        for ts, used in window:
            if requests < self.limits.rpm * pace and tokens + est_tokens <= self.limits.tpm * pace:
                break
            requests -= 1
            tokens -= used
            wait = ts + WINDOW_S - now + 0.001  # clear float rounding at the window edge
        return wait


def _totals(db: sqlite3.Connection, since: float) -> tuple[int, int]:
    return db.execute(
        "SELECT COUNT(*), COALESCE(SUM(tokens), 0) FROM requests WHERE ts >= ?", (since,)
    ).fetchone()


def _pace(db: sqlite3.Connection, now: float) -> float:
    """1, or less after repeated 429s. A request too big for a lowered cap still goes when nothing else is in the window."""
    refusals = db.execute("SELECT COUNT(*) FROM refusals WHERE ts > ?", (now - SLOW_FOR_S,)).fetchone()[0]
    return max(0.5, 1 - 0.1 * max(0, refusals - 1))


def _refusals_in_a_row(db: sqlite3.Connection) -> int:
    return db.execute("SELECT COUNT(*) FROM refusals WHERE ts > (SELECT COALESCE(MAX(ts), 0) FROM last_answer)").fetchone()[0]


def _blocked_until(db: sqlite3.Connection) -> float:
    return db.execute("SELECT COALESCE(MAX(until), 0) FROM blocks").fetchone()[0]
