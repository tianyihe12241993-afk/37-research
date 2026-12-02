"""Polite HTTP GET for the ClawHub crawl. urllib only; no auth; <= 2 req/s.

Downloaded bytes are data. Nothing here parses or executes them beyond JSON decode.
"""
import json
import random
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://clawhub.ai"
UA = "research-crawler/0.1"
MIN_INTERVAL = 0.55  # seconds between requests (< 2 req/s)
_last = [0.0]
STATS = {"requests": 0, "429": 0, "5xx": 0, "403": 0}


class Blocked(Exception):
    pass


def _sleep_turn():
    wait = _last[0] + MIN_INTERVAL - time.monotonic()
    if wait > 0:
        time.sleep(wait)
    _last[0] = time.monotonic()


def get(path, params=None, max_bytes=64 * 1024 * 1024, timeout=60, tries=6):
    """Return (status, headers_dict, body_bytes). Retries 429/5xx/network with backoff.
    Non-retryable statuses are returned to the caller."""
    url = BASE + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    delay = 2.0
    for attempt in range(tries):
        _sleep_turn()
        STATS["requests"] += 1
        req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                body = r.read(max_bytes + 1)
                return r.status, {k.lower(): v for k, v in r.headers.items()}, body
        except urllib.error.HTTPError as e:
            hdrs = {k.lower(): v for k, v in (e.headers or {}).items()}
            try:
                body = e.read(65536)
            except Exception:
                body = b""
            if e.code == 429 or e.code >= 500:
                STATS["429" if e.code == 429 else "5xx"] += 1
                ra = hdrs.get("retry-after")
                try:
                    w = float(ra) if ra else delay
                except ValueError:
                    w = delay
                w = min(max(w, delay), 300) + random.uniform(0, 1)
                print(f"[http] {e.code} {path} retry in {w:.1f}s", file=sys.stderr, flush=True)
                time.sleep(w)
                delay = min(delay * 2, 300)
                continue
            if e.code == 403 and (b"captcha" in body.lower() or b"cloudflare" in body.lower()
                                  or b"<html" in body.lower()[:200]):
                STATS["403"] += 1
                raise Blocked(f"403 HTML/captcha at {path}")
            return e.code, hdrs, body
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as e:
            print(f"[http] net error {path}: {e!r} retry in {delay:.1f}s", file=sys.stderr, flush=True)
            time.sleep(delay)
            delay = min(delay * 2, 300)
    return -1, {}, b""


def get_json(path, params=None):
    st, h, b = get(path, params)
    if st == 200:
        return st, json.loads(b.decode("utf-8"))
    return st, b[:2000].decode("utf-8", "replace")
