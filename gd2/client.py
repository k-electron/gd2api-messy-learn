"""The only way this repo talks to the Decisions API: quota-guarded, cached, no hidden retries.

Photos stay files until the moment of sending: requests in memory, in the cache and in results name them by path or hash.
"""

from __future__ import annotations

import base64
import hashlib
import json
import math
import os
import re
import tempfile
import threading
import time
from collections import deque
from dataclasses import dataclass
from email.utils import parsedate_to_datetime
from functools import cache
from pathlib import Path
from typing import Any, Callable

import httpx

from . import MODEL
from .quota import RESET_MARGIN_S, Quota, QuotaExceeded, TooBig, next_reset
from .schema import IMAGE_TOKENS, ROOT, STATE_DIR, Item, Result

HOST = "generativelanguage.googleapis.com"
URL = f"https://{HOST}/v1beta/decisions"
TIMEOUT_S = 30.0
MAX_TRANSIENT_RETRIES = 2  # 5xx, timeouts, dropped connections
MAX_RATE_LIMIT_RETRIES = 4  # 429
LONG_BACK_OFF_S = 3600.0  # still 429 after those, and told to wait

# Tokens per character and per question, fitted to 1,148 live answers of the first experiment (gd2api-learn, 2026-12-25), then
# raised by SAFETY. The fit was off by up to 16% on a single request, so no estimate was below the real count.
SAFETY = 1.2
LETTER, SPACE, DIGIT, OTHER = 0.132, 0.634, 1.169, 0.542
REQUEST_OVERHEAD, QUESTION_OVERHEAD, OPTION_OVERHEAD = 29, 35, 2.6

BLOCK_CODES = {"safety", "prohibited_content", "blocklist", "image_safety", "content_blocked", "other"}


class ApiError(Exception):
    """One request failed. `status` is the HTTP status, or 0 when no response arrived."""

    def __init__(self, message: str, status: int = 0):
        super().__init__(message)
        self.status = status


class Blocked(ApiError):
    """A safety filter refused this request. Asking again would not help."""

    def __init__(self, reason: str, message: str, status: int):
        super().__init__(message, status)
        self.reason = reason


class AuthError(Exception):
    """No request can succeed until the key or network access is fixed.

    Deliberately not an ApiError, so per-item error handling cannot swallow it.
    """


@dataclass
class _Reply:
    response: dict[str, Any]
    ts: float
    latency_ms: float | None = None
    cached: bool = False


class Client:
    mock = False  # mock_client() sets this to True

    def __init__(
        self,
        quota: Quota | None = None,
        cache_dir: Path = STATE_DIR / "cache",
        model: str = MODEL,
        transport: httpx.BaseTransport | None = None,
        use_cache: bool = True,
    ):
        self.quota = quota or Quota()
        self.cache_dir = Path(cache_dir)
        self.model = model
        self.use_cache = use_cache
        self.sent = 0  # every attempt, including retries and failures
        self._sent_lock = threading.Lock()
        self._ratios: deque[float] = deque(maxlen=200)  # real tokens per estimated token, latest answers
        # trust_env stays on (the default) so HTTPS_PROXY and SSL_CERT_FILE are honoured.
        self._http = httpx.Client(transport=transport, timeout=TIMEOUT_S, follow_redirects=False)

    def ask(self, item: Item, *, fresh: bool = False, repeat: int = 0, on_send: Callable[[], None] = lambda: None) -> Result:
        """Answer one item. API failures become Result.error; AuthError and QuotaExceeded raise. `on_send` is called for every attempt."""
        request = item.request(self.model)
        result = Result(item.id, item.suite, self.model, response=None, ts=time.time(),
                        request_key=cache_key(request), meta=item.meta)  # fmt: skip
        try:
            reply = self._fetch(request, fresh, repeat, on_send)
        except ApiError as e:
            result.error, result.status = str(e), e.status
            result.blocked = getattr(e, "reason", None)
            return result
        result.response, result.ts = reply.response, reply.ts
        result.latency_ms, result.cached = reply.latency_ms, reply.cached
        return result

    def decide(
        self, input: str | list, questions: dict[str, dict], *, fresh: bool = False, repeat: int = 0
    ) -> dict[str, Any]:
        """Return the raw API response, or raise ApiError."""
        request = {"model": self.model, "input": input, "questions": questions}
        return self._fetch(request, fresh, repeat).response

    def _fetch(self, request: dict, fresh: bool, repeat: int, on_send: Callable[[], None] = lambda: None) -> _Reply:
        path = self.cache_dir / f"{cache_key(request, repeat)}.json"
        if self.use_cache and not fresh and (reply := _read_cache(path)):
            return reply
        reply = self._send(request, on_send)
        if self.use_cache:
            _write_cache(path, reply)
        return reply

    def _send(self, request: dict, on_send: Callable[[], None]) -> _Reply:
        """POST with retries. Every attempt reserves quota, because Google may count it."""
        estimate = estimate_tokens(request)
        body = _with_photos(request)
        transient = 0
        while True:
            headers = {"x-goog-api-key": _api_key()}
            try:
                reservation = self.quota.reserve(self._corrected(estimate))
            except TooBig as e:
                raise ApiError(f"not sent: {e}", 413) from None
            with self._sent_lock:
                self.sent += 1
                on_send()
            start = time.perf_counter()
            try:
                http = self._http.post(URL, json=body, headers=headers)
            except httpx.RequestError as e:  # includes undecodable bodies, not just transport
                self.quota.settle(reservation)
                _raise_if_blocked_by_proxy(e)
                if transient >= MAX_TRANSIENT_RETRIES:
                    raise ApiError(_redact(f"{type(e).__name__}: {e}")) from e
                self.quota.sleep(2.0**transient)
                transient += 1
                continue
            latency_ms = (time.perf_counter() - start) * 1000
            tokens = _tokens_used(http)
            in_a_row = 0
            try:
                if http.status_code == 429:  # first, because settling wakes the requests that wait
                    in_a_row = self._back_off(http, _error_body(http))
            finally:
                self.quota.settle(reservation, tokens)

            if http.status_code == 200:
                response = _parse_success(http)
                if tokens is not None:
                    with self._sent_lock:
                        self._ratios.append(tokens / estimate)
                _raise_if_unanswered(response, request["questions"])
                return _Reply(response, time.time(), latency_ms)

            error = _error_body(http)
            _raise_if_auth(http.status_code, error)
            _raise_if_blocked(http.status_code, error)
            failure = ApiError(_describe(http.status_code, error), http.status_code)
            if http.status_code == 429:
                if in_a_row > MAX_RATE_LIMIT_RETRIES:
                    if not self.quota.wait:  # every other item would fail the same way, so end the run
                        raise QuotaExceeded(f"Still rate limited after {MAX_RATE_LIMIT_RETRIES} retries: {failure}")
                    self.quota.block_until(self.quota.clock() + LONG_BACK_OFF_S)
            elif http.status_code >= 500 and transient < MAX_TRANSIENT_RETRIES:
                self.quota.sleep(2.0**transient)
                transient += 1
            else:
                raise failure

    def _corrected(self, estimate: int) -> int:
        """`estimate_tokens` is too high on purpose. Once there are enough answers, reserve what would have been enough for each of them."""
        with self._sent_lock:
            enough = max(self._ratios) if len(self._ratios) >= 30 else 1.0
        return math.ceil(estimate * min(1.0, enough))

    def _back_off(self, http: httpx.Response, error: dict) -> int:
        """Record a 429 in the shared ledger; the next reserve() of any process waits it out. Returns how many there were in a row."""
        now = self.quota.clock()
        if _is_daily_limit(error):
            self.quota.block_until(next_reset(now) + RESET_MARGIN_S)
            if self.quota.wait:
                return 0
            raise QuotaExceeded(f"Google says the daily limit is reached: {_describe(429, error)}")
        in_a_row = self.quota.refused()
        delay = _retry_delay(http, error, now)
        if delay is None:
            delay = min(60.0, 15.0 * 2 ** (in_a_row - 1))
        self.quota.block_until(now + max(delay, 1.0))
        return in_a_row


def estimate_tokens(request: dict) -> int:
    """Overestimate the input tokens: text by its characters, each image at the documented maximum."""
    text = 0.0
    images = 0
    for block in _blocks(request["input"]):
        if block.get("type") == "text":
            text += text_tokens(block["text"])
        elif block.get("type") == "image":
            images += IMAGE_TOKENS.get(block.get("resolution"), IMAGE_TOKENS["high"])
        else:
            raise ValueError(f"cannot estimate the tokens of a {block.get('type')!r} block")
    text += REQUEST_OVERHEAD
    for q in request["questions"].values():
        criteria = q.get("criteria") or {}
        texts = list(criteria)  # option keys or score levels; the model sees both
        if isinstance(criteria, dict):
            texts += criteria.values()
        text += QUESTION_OVERHEAD + OPTION_OVERHEAD * len(criteria)
        text += sum(text_tokens(t or "") for t in (q.get("instructions"), *texts))
    return math.ceil(SAFETY * text) + images


def _blocks(input: str | list) -> list[dict]:
    return [{"type": "text", "text": input}] if isinstance(input, str) else input


_KINDS = [(LETTER, b"ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"), (SPACE, b" \n\t\r\v\f"), (DIGIT, b"0123456789"),
          (1.0, bytes(range(128, 256)))]  # other scripts: a token per byte, not measured


def text_tokens(text: str) -> float:
    raw = text.encode("utf-8", "surrogatepass")
    total, rest = 0.0, len(raw)
    for weight, characters in _KINDS:
        n = len(raw) - len(raw.translate(None, characters))
        total += weight * n
        rest -= n
    return total + OTHER * rest


@cache
def _photo_hash(path: Path, changed: int) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _map_photos(request: dict, of: Any) -> dict:
    """The request with the `path` of each image block replaced by the fields that `of(path)` gives."""
    if isinstance(request["input"], str):
        return request
    blocks = []
    for block in request["input"]:
        if "path" in block:
            path = ROOT / block["path"]  # an absolute path stays as it is
            block = {k: v for k, v in block.items() if k != "path"} | of(path)
        blocks.append(block)
    return request | {"input": blocks}


def _with_photos(request: dict) -> dict:
    """The request as Google wants it."""
    return _map_photos(request, lambda path: {"data": base64.b64encode(path.read_bytes()).decode("ascii")})


def cache_key(request: dict, repeat: int = 0) -> str:
    """Identifies a request by its content. A photo counts by what is in the file, not by its path."""
    request = _map_photos(request, lambda path: {"sha256": _photo_hash(path, path.stat().st_mtime_ns)})
    # Keys are not sorted: question order can shift scores (batch packing), so it must matter.
    canonical = json.dumps([request, repeat], separators=(",", ":"))
    return hashlib.sha256(canonical.encode()).hexdigest()


def _read_cache(path: Path) -> _Reply | None:
    try:
        saved = json.loads(path.read_text(encoding="utf-8"))
        return _Reply(saved["response"], saved["ts"], cached=True)
    except (OSError, ValueError, KeyError, TypeError):
        return None  # missing or damaged: ask again


def _write_cache(path: Path, reply: _Reply) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    # Write then rename, so a concurrent reader never sees half a file.
    with tempfile.NamedTemporaryFile(
        "w", dir=path.parent, suffix=".tmp", delete=False, encoding="utf-8"
    ) as f:
        json.dump({"ts": reply.ts, "response": reply.response}, f)
    os.replace(f.name, path)


def _api_key() -> str:
    # In Claude Code cloud sessions the key is not in the environment: an egress proxy replaces
    # this header with the real key, so a placeholder is the right thing to send.
    key = os.environ.get("GEMINI_API_KEY", "").strip() or "placeholder-set-by-proxy"
    if not re.fullmatch(r"[\x21-\x7e]+", key):  # httpx would quote the bad key in its error
        raise AuthError("GEMINI_API_KEY contains spaces or non-ASCII characters; copy it again.")
    return key


def _redact(text: str) -> str:
    return text.replace(_api_key(), "[key]")


def _tokens_used(http: httpx.Response) -> int | None:
    """None if the response does not say. Never raises: whatever came back, the request has to be settled."""
    try:
        tokens = http.json()["usage"]["total_input_tokens"]
    except (ValueError, KeyError, TypeError):
        return None
    return tokens if type(tokens) is int and tokens >= 0 else None


def _parse_success(http: httpx.Response) -> dict[str, Any]:
    try:
        body = http.json()
    except ValueError:
        body = None
    if not isinstance(body, dict):
        raise ApiError(f"HTTP 200 but no answers: {_redact(http.text[:300])}", 200)
    return body


def _raise_if_unanswered(body: dict[str, Any], questions: dict[str, dict]) -> None:
    """Google documents safety blocks in two ways. This is the one with HTTP 200, no answers and a reason."""
    answers = body.get("answers") or {}
    if isinstance(answers, dict) and answers.keys() >= questions.keys():
        return
    feedback = body.get("prompt_feedback")
    reason = feedback.get("block_reason") if isinstance(feedback, dict) else None
    if not answers and reason:
        raise Blocked(str(reason).lower(), f"HTTP 200 blocked: {_redact(json.dumps(feedback))[:300]}", 200)
    raise ApiError(f"HTTP 200 but answers are missing: {_redact(json.dumps(body))[:300]}", 200)


def _raise_if_blocked(status: int, error: dict) -> None:
    """The other way: HTTP 400 with a word as its code."""
    words = {str(error.get(k)).lower() for k in ("code", "status")} & BLOCK_CODES
    if status == 400 and words:
        raise Blocked(min(words), _describe(status, error), status)


def _error_body(http: httpx.Response) -> dict[str, Any]:
    try:
        error = http.json()["error"]
    except (ValueError, KeyError, TypeError):
        error = None
    return error if isinstance(error, dict) else {"message": _redact(http.text)[:500]}


def _details(error: dict) -> list[dict]:
    details = error.get("details")
    return [d for d in details if isinstance(d, dict)] if isinstance(details, list) else []


def _describe(status: int, error: dict) -> str:
    # `code` can be the number again or a word such as "safety"; keep any word.
    words = [str(c) for c in (error.get("status"), error.get("code")) if c and c != status]
    label = " ".join([f"HTTP {status}", *words])
    return _redact(f"{label}: {error.get('message') or '(no message)'}")


def _raise_if_auth(status: int, error: dict) -> None:
    bad_key = any(d.get("reason") == "API_KEY_INVALID" for d in _details(error)) or (
        status == 400 and "api key not valid" in str(error.get("message")).lower()
    )
    if status not in (401, 403) and not bad_key:
        return
    if os.environ.get("GEMINI_API_KEY", "").strip():
        fix = "Check GEMINI_API_KEY (free keys: https://aistudio.google.com/apikey)."
    else:
        fix = (
            "GEMINI_API_KEY is not set. Set it (free keys: https://aistudio.google.com/apikey), "
            f"or in a Claude Code cloud session save the key as a network secret for {HOST}, "
            "header x-goog-api-key."
        )
    raise AuthError(f"{fix} The server said: {_describe(status, error)}")


def _raise_if_blocked_by_proxy(e: httpx.RequestError) -> None:
    if isinstance(e, httpx.ProxyError) and str(e).startswith(("403", "407")):
        raise AuthError(
            f"The network proxy refused the connection ({e}). "
            f"Allow {HOST} in this environment's network settings."
        ) from e


def _is_daily_limit(error: dict) -> bool:
    """Trust the structured quota id when there is one; otherwise read the message."""
    quota_ids = [
        str(v.get("quotaId", ""))
        for d in _details(error)
        for v in d.get("violations") or []
        if isinstance(v, dict)
    ]
    text = " ".join(quota_ids).strip() or str(error.get("message", ""))
    return bool(re.search(r"per[\s_-]?day|daily", text, re.IGNORECASE))


def _retry_delay(http: httpx.Response, error: dict, now: float) -> float | None:
    """The longest wait the server asked for, or None if it did not say."""
    delays = []
    if header := http.headers.get("retry-after"):
        try:
            delays.append(float(header))
        except ValueError:
            try:
                delays.append(parsedate_to_datetime(header).timestamp() - now)
            except ValueError:
                pass
    for d in _details(error):
        if match := re.fullmatch(r"(\d+(?:\.\d+)?)s", str(d.get("retryDelay", ""))):
            delays.append(float(match[1]))
    return max((d for d in delays if math.isfinite(d)), default=None)
