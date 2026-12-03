"""Polite HTTP client (urllib only, no auth).

- generic User-Agent "research-crawler/0.1"
- one global rate limiter per process: at most 1 request per min_interval seconds, plus jitter
- 429 / 5xx / network errors: honour Retry-After, else exponential backoff; give up after `tries`
- 403: an HTML/captcha 403 stops at once; `max_consecutive_403` 403s in a row stop the run
  (raises Blocked); any other response resets the count
Never curl/wget. Response bodies are data: only JSON-decoded on request, never executed.
"""
import json
import random
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request

UA = "research-crawler/0.1"


class Blocked(Exception):
    pass


class RateLimiter:
    def __init__(self, min_interval=1.0, jitter=0.3, clock=time.monotonic, sleep=time.sleep):
        self.min_interval, self.jitter = min_interval, jitter
        self.clock, self.sleep = clock, sleep
        self._last = None
        self._lock = threading.Lock()

    def wait(self):
        with self._lock:
            if self._last is not None:
                gap = self.min_interval + random.uniform(0, self.jitter)
                w = self._last + gap - self.clock()
                if w > 0:
                    self.sleep(w)
            self._last = self.clock()


_GLOBAL = RateLimiter()


def global_limiter():
    return _GLOBAL


class Client:
    def __init__(self, base="", limiter=None, tries=6, max_consecutive_403=10, timeout=60,
                 opener=None, sleep=time.sleep, log=None, max_backoff=300.0):
        self.base = base
        self.limiter = limiter or _GLOBAL
        self.tries, self.max_403, self.timeout = tries, max_consecutive_403, timeout
        self.opener = opener or urllib.request.urlopen
        self.sleep = sleep
        self.log = log or (lambda m: print(m, file=sys.stderr, flush=True))
        self.max_backoff = max_backoff
        self.consecutive_403 = 0
        self.stats = {"requests": 0, "429": 0, "5xx": 0, "403": 0, "net": 0, "gave_up": 0}

    def url(self, path, params=None):
        u = path if path.startswith("http") else self.base + path
        if params:
            u += ("&" if "?" in u else "?") + urllib.parse.urlencode(params)
        return u

    def get(self, path, params=None, max_bytes=64 * 1024 * 1024, headers=None):
        """(status, headers_lower, body). status -1 = gave up on network errors / retries."""
        url = self.url(path, params)
        delay = 2.0
        hdrs = {"User-Agent": UA, "Accept": "*/*"}
        hdrs.update(headers or {})
        for attempt in range(self.tries):
            self.limiter.wait()
            self.stats["requests"] += 1
            req = urllib.request.Request(url, headers=hdrs)
            try:
                with self.opener(req, timeout=self.timeout) as r:
                    body = r.read(max_bytes + 1)
                    self.consecutive_403 = 0
                    return r.status, {k.lower(): v for k, v in r.headers.items()}, body
            except urllib.error.HTTPError as e:
                h = {k.lower(): v for k, v in (e.headers or {}).items()}
                try:
                    body = e.read(65536)
                except Exception:
                    body = b""
                if e.code == 429 or e.code >= 500:
                    self.stats["429" if e.code == 429 else "5xx"] += 1
                    w = delay
                    ra = h.get("retry-after")
                    if ra:
                        try:
                            w = max(float(ra), delay)
                        except ValueError:
                            pass
                    w = min(w, self.max_backoff) + random.uniform(0, 1)
                    self.log(f"[http] {e.code} {path} retry in {w:.1f}s")
                    self.sleep(w)
                    delay = min(delay * 2, self.max_backoff)
                    continue
                if e.code == 403:
                    self.stats["403"] += 1
                    self.consecutive_403 += 1
                    low = body.lower()
                    if b"captcha" in low or b"cloudflare" in low or b"<html" in low[:200]:
                        raise Blocked(f"403 HTML/captcha at {path}")
                    if self.consecutive_403 >= self.max_403:
                        raise Blocked(f"{self.consecutive_403} consecutive 403s (last {path})")
                    return e.code, h, body
                self.consecutive_403 = 0
                return e.code, h, body
            except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as e:
                self.stats["net"] += 1
                self.log(f"[http] net error {path}: {e.__class__.__name__} retry in {delay:.1f}s")
                self.sleep(delay)
                delay = min(delay * 2, self.max_backoff)
        self.stats["gave_up"] += 1
        return -1, {}, b""

    def get_json(self, path, params=None):
        st, h, b = self.get(path, params)
        if st == 200:
            return st, json.loads(b.decode("utf-8"))
        return st, b[:2000].decode("utf-8", "replace")
