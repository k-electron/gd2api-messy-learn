"""A run takes days: it must stop when told to, survive any other stop, keep what it has, and count what it sent."""

import json
import signal
import subprocess
import sys
import time
from collections import Counter

import httpx
import pytest

from gd2 import run as run_module
from gd2.client import Client, cache_key
from gd2.quota import Limits, Quota
from gd2.run import WORKERS, Part, load_run, read_answers, stream, stream_together
from gd2.schema import ROOT, Item, Result

NOUL = {"q": {"type": "noul", "instructions": "Is it?"}}
BODY = {"answers": {"q": {"type": "noul", "noul": 0.9, "confidence": 0.9}},
        "usage": {"total_input_tokens": 9, "input_tokens_by_modality": [{"modality": "text", "tokens": 7}, {"modality": "image", "tokens": 2}]}}
ITEMS = [Item(f"i{k}", "messy", f"text {k}", NOUL, meta={"of": f"k{k}"}) for k in range(40)]


def fine(n=0, text=""):
    return httpx.Response(200, json=BODY)


def down(n=0, text=""):
    return httpx.Response(503, json={"error": {"message": "down"}})


@pytest.fixture
def make(tmp_path, monkeypatch):
    """A new client without any cache, as in a new container. `answer(n, text)` gives the reply to the nth request."""
    monkeypatch.setenv("GEMINI_API_KEY", "k")
    count = Counter()

    def make(answer=fine, *, wait=False, limits=Limits()):
        count["clients"] += 1
        slept, n = [], Counter()

        def handler(request):
            n["sent"] += 1
            return answer(n["sent"], json.loads(request.content)["input"])

        quota = Quota(tmp_path / f"q{count['clients']}.sqlite", limits, lambda: 1.8e9 + sum(slept), slept.append, wait)
        client = Client(quota, tmp_path / f"cache{count['clients']}", transport=httpx.MockTransport(handler))
        client.slept = slept
        return client

    return make


def folder(out):
    return json.loads((out / "meta.json").read_text()), read_answers(out / "results.jsonl")


def after(n, late):
    """Answer n requests, then call late() for every other one."""
    return lambda k, text: fine() if k <= n else late()


def raising(error):
    def late():
        raise error
    return late


def refused():
    return httpx.Response(401, json={"error": {"message": "no"}})


@pytest.mark.parametrize("error", [KeyboardInterrupt(), RuntimeError("bug")])
def test_interrupt_or_crash_stops_sending_and_saves(make, tmp_path, error):
    client = make(after(10, raising(error)))
    with pytest.raises(type(error)):
        stream(client, ITEMS, tmp_path / "run", {})
    meta, results = folder(tmp_path / "run")
    assert client.sent <= 10 + 2 * WORKERS  # those already on their way
    assert len(results) == meta["answered"] == 10
    assert type(error).__name__ in meta["stopped_early"]


def test_persistent_429_ends_the_run(make, tmp_path):
    client = make(lambda n, text: httpx.Response(429, json={"error": {"message": "slow down"}}))
    stream(client, ITEMS, tmp_path / "run", {})
    meta, results = folder(tmp_path / "run")
    assert client.sent <= WORKERS + 5  # those already on their way, then one at a time
    assert "QuotaExceeded" in meta["stopped_early"] and results == []


def test_scattered_429s_lose_no_answer(make, tmp_path):
    slow_down = httpx.Response(429, json={"error": {"message": "slow down", "details": [{"@type": "x/google.rpc.RetryInfo", "retryDelay": "7s"}]}})
    client = make(lambda n, text: slow_down if n % 9 == 0 else fine())
    stream(client, ITEMS, tmp_path / "run", {})
    meta, results = folder(tmp_path / "run")
    assert sorted(r.item_id for r in results) == sorted(i.id for i in ITEMS) and all(r.response for r in results)
    assert meta["stopped_early"] is None and client.quota.usage()["pace"] < 1


def test_continues_in_the_same_folder_and_adds_up(make, tmp_path):
    out = tmp_path / "run"
    first = make(after(10, refused))
    stream(first, ITEMS, out, {"limit": 40})
    meta, results = folder(out)
    assert meta["finished"] is None and "AuthError" in meta["stopped_early"]
    assert (meta["planned_items"], meta["answered"], len(results)) == (40, 10, 10)
    second = make()
    stream(second, ITEMS, out, {"limit": 40})
    again, results = folder(out)
    assert second.sent == 30 and sorted(r.item_id for r in results) == sorted(i.id for i in ITEMS)
    assert again["finished"] and again["stopped_early"] is None and again["started"] == meta["started"]
    assert again["answered"] == 40 and again["input_tokens"] == 360 and again["recipe"] == {"limit": 40}
    assert again["input_tokens_by_modality"] == {"text": 280, "image": 80}
    assert again["requests_sent"] == first.sent + 30 == meta["requests_sent"] + 30
    third = make()
    stream(third, ITEMS, out, {})
    assert third.sent == 0 and folder(out)[0] == again  # complete: nothing changes


def test_every_result_says_what_it_is_about(make, tmp_path):
    stream(make(), ITEMS, tmp_path / "run", {})
    meta, results = load_run(tmp_path / "run")
    assert results.keys() == {i.id for i in ITEMS}
    assert results["i7"].meta == {"of": "k7"} and results["i7"].request_key == cache_key(ITEMS[7].request("gemini-decision-2"))


def test_failed_requests_are_asked_again_at_the_end(make, tmp_path):
    seen = Counter()

    def flaky(n, text):
        seen[text] += 1
        return down() if text == "text 3" and seen[text] <= 3 else fine()  # 3: the client's own attempts

    client = make(flaky)
    stream(client, ITEMS, tmp_path / "run", {})
    meta, lines = folder(tmp_path / "run")
    assert (meta["answered"], meta["errors"], len(lines), client.sent) == (40, 0, 41, 43)
    assert not load_run(tmp_path / "run")[1]["i3"].error


def test_a_rejected_request_waits_for_the_next_start(make, tmp_path):
    bad = lambda n, text: httpx.Response(400, json={"error": {"message": "odd"}}) if text == "text 3" else fine()  # noqa: E731
    first, second = make(bad), make()
    stream(first, ITEMS, tmp_path / "run", {})
    meta, _ = folder(tmp_path / "run")
    assert first.sent == 40 and (meta["answered"], meta["errors"]) == (39, 1) and meta["finished"]
    stream(second, ITEMS, tmp_path / "run", {})
    assert second.sent == 1 and folder(tmp_path / "run")[0]["answered"] == 40


def test_blocked_requests_are_settled_and_never_an_outage(make, tmp_path):
    first, second = make(lambda n, text: httpx.Response(400, json={"error": {"code": "safety", "message": "no"}})), make()
    stream(first, ITEMS, tmp_path / "run", {})
    meta, results = folder(tmp_path / "run")
    assert (meta["blocked"], meta["errors"], meta["answered"], first.sent) == (40, 0, 0, 40) and meta["finished"]
    assert all(r.blocked == "safety" for r in results)
    stream(second, ITEMS, tmp_path / "run", {})
    assert second.sent == 0


def test_daily_cap_stops_cleanly_or_is_waited_out(make, tmp_path):
    client = make(limits=Limits(rpd=15))
    stream(client, ITEMS, tmp_path / "a", {})
    meta, results = folder(tmp_path / "a")
    assert client.sent == len(results) == meta["answered"] == 15
    assert "daily budget" in meta["stopped_early"] and meta["finished"] is None
    client = make(limits=Limits(rpd=15), wait=True)
    stream(client, ITEMS, tmp_path / "b", {})
    meta, _ = folder(tmp_path / "b")
    assert meta["answered"] == client.sent == 40 and meta["finished"]
    assert 24 * 3600 < sum(client.slept) < 3 * 24 * 3600


def test_an_outage_stops_the_run_or_is_waited_out(make, tmp_path):
    stream(make(down), ITEMS, tmp_path / "a", {})
    meta, _ = folder(tmp_path / "a")
    assert "Outage" in meta["stopped_early"] and meta["finished"] is None and meta["errors"] < 30
    client = make(lambda n, text: down() if n <= 200 else fine(), wait=True)
    stream(client, ITEMS, tmp_path / "b", {})
    meta, _ = folder(tmp_path / "b")
    assert meta["finished"] and meta["answered"] == 40 and meta["errors"] == 0
    assert sum(client.slept) > run_module.PAUSE_S


def test_waiting_for_an_outage_has_an_end(make, tmp_path, monkeypatch):
    monkeypatch.setattr(run_module, "MAX_PAUSES", 1)
    stream(make(down, wait=True), ITEMS + [Item(f"j{k}", "s", f"more {k}", NOUL) for k in range(40)], tmp_path / "run", {})
    assert "Outage" in folder(tmp_path / "run")[0]["stopped_early"]


def test_refuses_to_mix(make, tmp_path):
    out = tmp_path / "run"
    stream(make(), ITEMS[:5], out, {})
    changed = [*ITEMS[:4], Item("i4", "messy", "another text", NOUL)]
    before = (out / "results.jsonl").read_bytes()
    for items, mock in ((changed, False), (ITEMS[:4], False), (ITEMS[:5], True)):
        client = make()
        client.mock = mock
        with pytest.raises(SystemExit, match="other requests"):
            stream(client, items, out, {})
        assert client.sent == 0
    assert (out / "results.jsonl").read_bytes() == before
    stream(make(), ITEMS[:5][::-1], out, {})  # the order does not matter


def test_several_folders_in_one_run(make, tmp_path):
    parts = [Part(ITEMS[:25], tmp_path / "a", {}), Part(ITEMS[25:], tmp_path / "b", {})]
    order = sorted(((p, n) for p in (0, 1) for n in range(len(parts[p].items))), key=lambda one: one[1])
    seen = []
    first = make(lambda n, text: seen.append(text) or (fine() if n <= 20 else refused()))
    stream_together(first, parts, order, workers=1)
    assert seen[:4] == ["text 0", "text 25", "text 1", "text 26"]
    a, b = folder(tmp_path / "a")[0], folder(tmp_path / "b")[0]
    assert (a["answered"], b["answered"]) == (10, 10) and "AuthError" in a["stopped_early"] and a["requests_sent"] + b["requests_sent"] == first.sent
    second = make()
    stream_together(second, parts, order)
    a, b = folder(tmp_path / "a")[0], folder(tmp_path / "b")[0]
    assert (a["answered"], b["answered"], second.sent) == (25, 15, 20) and a["finished"] and b["finished"]


def test_an_answer_is_reused_only_for_the_same_request(make, tmp_path):
    stream(make(), ITEMS[:5], tmp_path / "pilot", {})
    changed = [Item("i0", "messy", "another text", NOUL), *ITEMS[1:]]
    client = make()
    stream_together(client, [Part(changed, tmp_path / "run", {}, reuse=tmp_path / "pilot")])
    meta, results = load_run(tmp_path / "run")
    assert client.sent == 36 and meta["answered"] == 40 and meta["answers_from_cache"] == 4 and meta["input_tokens"] == 36 * 9
    assert results["i1"].cached and not results["i0"].cached


def test_a_long_run_fills_several_files(make, tmp_path, monkeypatch):
    monkeypatch.setattr(run_module, "PART_BYTES", 3_000)
    out = tmp_path / "run"
    stream(make(after(20, refused)), ITEMS, out, {})
    stream(make(), ITEMS, out, {})
    files = sorted(p.name for p in out.glob("results*"))
    assert files[:2] == ["results-002.jsonl", "results-003.jsonl"] and max(p.stat().st_size for p in out.glob("results*")) < 4_000
    meta, results = load_run(out)
    assert results.keys() == {i.id for i in ITEMS} and meta["answered"] == 40


def test_a_run_can_grow(make, tmp_path):
    stream(make(), ITEMS[:5], tmp_path / "run", {"limit": 5})
    client = make()
    stream(client, ITEMS, tmp_path / "run", {"limit": 40})
    meta, _ = folder(tmp_path / "run")
    assert client.sent == 35 and meta["answered"] == meta["planned_items"] == 40 and meta["recipe"] == {"limit": 40}


def test_items_need_their_own_names(make, tmp_path):
    for items in ([ITEMS[0], ITEMS[0]], [ITEMS[0], Item("i0", "messy", "other", NOUL)]):
        with pytest.raises(ValueError):
            stream(make(), items, tmp_path / "run", {})


def test_one_writer_at_a_time(make, tmp_path):
    journal = run_module.Journal(tmp_path / "run", make(), ITEMS, {})
    with pytest.raises(SystemExit, match="another process"):
        run_module.Journal(tmp_path / "run", make(), ITEMS, {})
    journal.close()
    run_module.Journal(tmp_path / "run", make(), ITEMS, {}).close()


@pytest.mark.parametrize("tail, kept", [(b'{"item_id": "i7", "sui', 3), ("nä".encode()[:2], 3), (None, 4)])
def test_a_cut_off_last_line(make, tmp_path, tail, kept):
    out = tmp_path / "run"
    out.mkdir()
    keys = [cache_key(i.request("gemini-decision-2")) for i in ITEMS]
    lines = [json.dumps(Result(f"i{k}", "messy", "m", BODY, request_key=keys[k]).__dict__).encode() for k in range(4)]
    path = out / "results.jsonl"
    path.write_bytes(b"\n".join(lines[:3]) + b"\n" + (tail or lines[3]))  # None: whole, but for its line end
    assert len(read_answers(path)) == kept
    client = make()
    stream(client, ITEMS, out, {})
    assert client.sent == 40 - kept and len(path.read_bytes().splitlines()) == 40 == len(folder(out)[1])


def test_damage_in_the_middle_is_not_hidden(tmp_path):
    path = tmp_path / "results.jsonl"
    path.write_text('{"half\n' + json.dumps(Result("a", "s", "m", BODY).__dict__) + "\n")
    with pytest.raises(ValueError, match="line 1 is damaged"):
        read_answers(path)


# --- a real process, killed -----------------------------------------------------------------------

SLOW_RUN = """
import sys, time
from pathlib import Path
from gd2 import run
from gd2.mock import mock_client
from gd2.schema import Item
items = [Item(f"i{k}", "messy", f"text {k}", {"q": {"type": "noul", "instructions": "Is it?"}}) for k in range(300)]
client = mock_client()
ask = client.ask
client.ask = lambda item, **more: (time.sleep(float(sys.argv[2])), ask(item, **more))[1]
run.stream(client, items, Path(sys.argv[1]), {})
"""


def start(out, pause):
    return subprocess.Popen([sys.executable, "-c", SLOW_RUN, str(out), str(pause)], cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)


@pytest.mark.parametrize("sign", [signal.SIGTERM, signal.SIGKILL])
def test_killed_run_ends_like_one_that_was_not(tmp_path, sign):
    out = tmp_path / "run"
    broken = start(out, 0.02)
    while not (out / "results.jsonl").exists() or (out / "results.jsonl").read_bytes().count(b"\n") < 30:
        assert broken.poll() is None
        time.sleep(0.01)
    broken.send_signal(sign)
    broken.wait()
    meta, results = folder(out)
    assert 30 <= len(results) < 300 and meta["finished"] is None
    assert (meta["stopped_early"] is None) == (sign == signal.SIGKILL)
    log = start(out, 0).communicate()[0]
    meta, results = folder(out)
    assert meta["finished"] and len(results) == len({r.item_id for r in results}) == meta["answered"] == 300, log
