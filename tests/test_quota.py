import multiprocessing
import random
import threading
import time
from collections import Counter
from datetime import datetime

import pytest

from gd2.quota import (
    PACIFIC,
    PROBE_EVERY_S,
    PUBLISHED_RPD,
    PUBLISHED_RPM,
    PUBLISHED_TPM,
    RESET_MARGIN_S,
    WINDOW_S,
    Limits,
    Quota,
    QuotaExceeded,
    Stopped,
    TooBig,
    day_start,
    next_reset,
)


class Clock:
    def __init__(self, now):
        self.now = now
        self.slept = 0.0

    def __call__(self):
        return self.now

    def sleep(self, seconds):
        assert seconds > 0
        self.now += seconds
        self.slept += seconds


def pacific(*args):
    return datetime(*args, tzinfo=PACIFIC).timestamp()


NOON = pacific(2026, 12, 25, 12)
CAP = Limits()


@pytest.fixture
def clock():
    return Clock(NOON)


@pytest.fixture
def quota(tmp_path, clock):
    return Quota(tmp_path / "q.sqlite", clock=clock, sleep=clock.sleep)


def assert_within_published(sent):
    """sent: [(ts, tokens)] in time order. Checks every 60 s trailing window and Pacific day."""
    first = tokens = 0
    for last, (ts, used) in enumerate(sent):
        tokens += used
        while sent[first][0] <= ts - 60:
            tokens -= sent[first][1]
            first += 1
        assert last - first + 1 <= PUBLISHED_RPM
        assert tokens <= PUBLISHED_TPM
    days = Counter(datetime.fromtimestamp(ts, PACIFIC).date() for ts, _ in sent)
    assert max(days.values()) <= PUBLISHED_RPD


@pytest.mark.parametrize("max_tokens", [50, 3_000, CAP.tpm])
def test_never_exceeds_published_limits(quota, clock, max_tokens):
    rng = random.Random(max_tokens)
    sent = []
    for _ in range(1_500):
        estimate = rng.randint(1, max_tokens)
        actual = int(estimate * rng.uniform(0.4, 1.04))  # sometimes too low, by less than our caps leave free
        request_id = quota.reserve(estimate)
        sent.append((clock.now, actual))
        clock.now += rng.expovariate(20)
        quota.settle(request_id, actual)
    assert_within_published(sent)


def test_daily_cap_holds_over_several_days_including_dst(tmp_path, clock):
    quota = Quota(tmp_path / "q", Limits(rpd=500), clock, clock.sleep)
    clock.now = pacific(2026, 3, 6, 22)  # DST starts on the 8th
    per_day, refused = Counter(), 0
    while clock.now < pacific(2026, 3, 10):
        try:
            quota.reserve(10)
            per_day[datetime.fromtimestamp(clock.now, PACIFIC).day] += 1
            clock.now += 30
        except QuotaExceeded:
            refused += 1
            clock.now += 600
    assert refused
    assert per_day == {6: 240, 7: 500, 8: 500, 9: 500}


def test_limits_leave_some_room_and_are_capped():
    assert CAP.rpm < PUBLISHED_RPM and CAP.tpm < PUBLISHED_TPM and CAP.rpd < PUBLISHED_RPD
    Limits(PUBLISHED_RPM, PUBLISHED_TPM, PUBLISHED_RPD)
    for bad in ({"rpm": 201}, {"tpm": 50_001}, {"rpd": 10_001}, {"rpm": 0}):
        with pytest.raises(ValueError):
            Limits(**bad)


def test_waits_for_request_and_token_room(quota, clock):
    for _ in range(quota.limits.rpm):
        quota.reserve(1)
    assert clock.slept == 0
    quota.reserve(1)
    assert clock.slept == pytest.approx(WINDOW_S, abs=0.1)
    quota.reserve(CAP.tpm - 1)
    assert clock.slept == pytest.approx(WINDOW_S, abs=0.1)
    quota.reserve(2)
    assert clock.slept == pytest.approx(2 * WINDOW_S, abs=0.1)


def test_settle_frees_or_takes_token_room(quota, clock):
    quota.settle(quota.reserve(CAP.tpm), 100)
    quota.settle(quota.reserve(100), CAP.tpm - 100)
    assert quota.usage()["minute"] == {"requests": 2, "tokens": CAP.tpm}
    assert clock.slept == 0
    quota.reserve(1)
    assert clock.slept > 60


def test_oversized_request_is_refused_and_not_counted(quota, clock):
    with pytest.raises(TooBig, match=f"{CAP.tpm + 1:,}"):
        quota.reserve(CAP.tpm + 1)
    assert quota.usage()["day"]["requests"] == 0
    assert clock.slept == 0


def test_daily_cap_raises_without_sleeping_until_midnight(tmp_path, clock):
    quota = Quota(tmp_path / "q", Limits(rpd=3), clock, clock.sleep)
    clock.now = pacific(2026, 12, 25, 23, 50)
    for _ in range(3):
        quota.reserve(1)
    clock.now = pacific(2026, 12, 25, 23, 59, 59)
    with pytest.raises(QuotaExceeded, match="2026-12-26 00:00 PST"):
        quota.reserve(1)
    assert clock.slept == 0
    clock.now = pacific(2026, 12, 26)
    quota.reserve(1)
    assert quota.usage()["day"]["requests"] == 1


@pytest.mark.parametrize("month, day, hours", [(3, 8, 23), (11, 1, 25), (12, 25, 24)])
def test_day_boundaries_follow_dst(month, day, hours):
    start = pacific(2026, month, day)
    end = start + hours * 3600
    for ts in (start, start + 5 * 3600, end - 1):
        assert day_start(ts) == start
        assert next_reset(ts) == end
    assert day_start(end) == end


def test_ledger_persists_across_instances(tmp_path, clock):
    first = Quota(tmp_path / "q", Limits(rpd=2), clock, clock.sleep)
    first.reserve(5)
    first.block_until(clock.now + 30)
    second = Quota(tmp_path / "q", Limits(rpd=2), clock, clock.sleep)
    second.reserve(5)
    assert clock.slept == pytest.approx(30)
    assert second.usage()["day"] == {"requests": 2, "tokens": 10}
    with pytest.raises(QuotaExceeded):
        first.reserve(5)


def test_block_is_never_shortened_and_long_blocks_raise(quota, clock):
    quota.block_until(clock.now + 100)
    quota.block_until(clock.now + 10)
    assert quota.usage()["blocked_until"]
    quota.reserve(1)
    assert clock.slept == pytest.approx(100)
    assert quota.usage()["blocked_until"] is None
    quota.block_until(clock.now + 3600)
    with pytest.raises(QuotaExceeded, match="told to stop until"):
        quota.reserve(1)


def test_wait_goes_on_after_every_reset(tmp_path, clock, capsys):
    quota = Quota(tmp_path / "q", Limits(rpd=100), clock, clock.sleep, wait=True)
    days = Counter()
    for _ in range(350):
        quota.reserve(10)
        days[datetime.fromtimestamp(clock.now, PACIFIC).day] += 1
    assert days == {25: 100, 26: 100, 27: 100, 28: 50}
    assert clock.now >= pacific(2026, 12, 28) + RESET_MARGIN_S
    assert capsys.readouterr().out.count("waiting until") == 3  # said once, not at every look


def test_wait_sits_out_a_long_block(tmp_path, clock):
    quota = Quota(tmp_path / "q", clock=clock, sleep=clock.sleep, wait=True)
    quota.block_until(clock.now + 7200)
    quota.reserve(1)
    assert clock.slept == pytest.approx(7200)
    with pytest.raises(TooBig):  # no day will help
        quota.reserve(CAP.tpm + 1)


def test_stop_ends_every_wait_at_once(tmp_path):
    quota = Quota(tmp_path / "q", Limits(rpd=1), clock=lambda: NOON, wait=True)  # real sleeping
    quota.reserve(1)
    ended = []

    def one():
        with pytest.raises(Stopped):
            quota.reserve(1)
        ended.append(1)

    threads = [threading.Thread(target=one) for _ in range(3)]
    for t in threads:
        t.start()
    quota.stop()
    for t in threads:
        t.join(timeout=10)
    assert len(ended) == 3
    assert quota.usage()["day"]["requests"] == 1


def test_a_big_request_is_not_overtaken_for_ever(tmp_path):
    """Small requests from other threads must not keep taking the room that a big one waits for."""
    lock, now = threading.Lock(), [NOON]

    def sleep(seconds):
        with lock:
            now[0] += seconds

    quota, order = Quota(tmp_path / "q", clock=lambda: now[0], sleep=sleep), []
    quota.reserve(30_000)
    first = threading.Event()

    def big():
        first.set()
        quota.reserve(38_000)
        order.append("big")

    def small():
        first.wait()
        for _ in range(100):
            quota.reserve(2_000)
            order.append("small")

    threads = [threading.Thread(target=f) for f in (big, small, small)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert order.index("big") < 100


def test_after_a_429_one_at_a_time_until_an_answer(quota, clock):
    quota.settle(quota.reserve(10), 10)
    clock.now += 1
    assert quota.refused() == 1
    quota.reserve(10)
    before = clock.slept
    quota.reserve(10)
    assert clock.slept - before == pytest.approx(PROBE_EVERY_S)
    assert quota.refused() == 2
    clock.now += 60
    quota.settle(quota.reserve(10), 10)
    before = clock.slept
    quota.reserve(10), quota.reserve(10)
    assert clock.slept == before
    clock.now += 60
    assert quota.refused() == 1


def test_the_largest_that_fits_goes_first(tmp_path):
    """Room for 20,000 tokens and three requests waiting: the biggest one of those that fit gets it."""
    now = [NOON]
    quota = Quota(tmp_path / "q", clock=lambda: now[0])  # sleeps for real, until woken
    first = quota.reserve(CAP.tpm)
    done = []
    threads = [threading.Thread(target=lambda n=n: done.append((n, quota.reserve(n)))) for n in (5_000, 30_000, 18_000)]
    for t in threads:
        t.start()
    while len(quota._queue) < 3:
        time.sleep(0.01)
    quota.settle(first, CAP.tpm - 20_000)
    while not done:
        time.sleep(0.01)
    assert [n for n, _ in done] == [18_000]
    now[0] += WINDOW_S + 1
    quota._wake_all()
    for t in threads:
        t.join(timeout=10)
    assert len(done) == 3


def test_a_request_counts_until_a_minute_after_its_answer(quota, clock):
    """Google may count it at any moment between sending and answer."""
    request_id = quota.reserve(CAP.tpm)
    clock.now += 25
    quota.settle(request_id, CAP.tpm)
    quota.reserve(1)
    assert clock.slept == pytest.approx(WINDOW_S, abs=0.1)
    request_id = quota.reserve(100)
    quota.settle(request_id)  # failed: the tokens are not known, so the estimate stays
    assert quota.usage()["minute"]["tokens"] == 101


def test_repeated_429s_lower_the_pace_for_a_while(quota, clock):
    def pace():
        return quota.usage()["pace"]

    quota.refused(), quota.refused()  # two requests of the same moment
    assert pace() == 1
    clock.now += 60
    quota.refused()
    assert pace() == pytest.approx(0.9)
    quota.reserve(CAP.tpm // 2)
    before = clock.slept
    quota.reserve(int(CAP.tpm * 0.45))  # would fit at full pace
    assert clock.slept > before
    quota.reserve(CAP.tpm)  # too big for the lowered cap, so it goes alone
    for _ in range(20):
        clock.now += 60
        quota.refused()
    assert pace() == 0.5
    clock.now += 1900
    assert pace() == 1


def test_days_follow_the_tighter_cap():
    limits = Limits()
    assert limits.days(2 * limits.rpd, 1_000) == 2
    assert limits.days(100, limits.tpm * 24 * 60) == pytest.approx(WINDOW_S / 60)


def _reserve_until_refused(path, n):
    quota = Quota(path, Limits(rpd=50), clock=lambda: NOON)
    done = 0
    for _ in range(n):
        try:
            quota.reserve(1)
            done += 1
        except QuotaExceeded:
            pass
    return done


def test_concurrent_threads_cannot_overshoot(tmp_path):
    done = []
    threads = [
        threading.Thread(target=lambda: done.append(_reserve_until_refused(tmp_path / "q", 20)))
        for _ in range(8)
    ]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    assert sum(done) == 50


class _WouldWait(Exception):
    pass


def _reserve_what_fits(path, tokens, n):
    def sleep(_):
        raise _WouldWait

    quota, sent = Quota(path, clock=lambda: NOON, sleep=sleep), 0
    for _ in range(n):
        try:
            quota.reserve(tokens)
            sent += tokens
        except _WouldWait:
            pass
    return sent


def test_concurrent_processes_share_one_minute(tmp_path):
    with multiprocessing.get_context("spawn").Pool(4) as pool:
        sent = pool.starmap(_reserve_what_fits, [(tmp_path / "q", tokens, 8) for tokens in (4_000, 5_500, 6_700, 8_000)])
    assert CAP.tpm - 8_000 < sum(sent) <= CAP.tpm


def test_concurrent_processes_cannot_overshoot(tmp_path):
    with multiprocessing.get_context("spawn").Pool(4) as pool:
        done = pool.starmap(_reserve_until_refused, [(tmp_path / "q", 20)] * 4)
    assert sum(done) == 50
