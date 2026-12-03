"""Unauthenticated GitHub repo search for SKILL.md skill repos (survey only).
Usage: python3 -I gh_search.py OUTDIR
Writes OUTDIR/search_raw.jsonl (one line per repo hit, with the query) and OUTDIR/search_totals.json.
Respects the search rate limit (10/min) by reading X-RateLimit headers."""
import json, sys, time, urllib.request, urllib.parse, os

OUT = sys.argv[1]
UA = {"User-Agent": "research-survey-client", "Accept": "application/vnd.github+json"}

def get(url):
    for attempt in range(4):
        req = urllib.request.Request(url, headers=UA)
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                h = dict(r.headers); d = json.load(r)
        except urllib.error.HTTPError as e:
            h = dict(e.headers); body = e.read()[:300].decode("utf8", "replace")
            if e.code in (403, 429):
                reset = int(h.get("X-RateLimit-Reset", time.time() + 60))
                wait = max(5, reset - time.time() + 2)
                print(f"rate limited {e.code}, sleep {wait:.0f}s", flush=True); time.sleep(wait); continue
            print("HTTP", e.code, url, body, flush=True); return None, h
        rem = int(h.get("X-RateLimit-Remaining", "1"))
        if rem <= 1:
            reset = int(h.get("X-RateLimit-Reset", time.time() + 60))
            wait = max(1, reset - time.time() + 2)
            print(f"remaining {rem}, sleep {wait:.0f}s", flush=True); time.sleep(wait)
        return d, h
    return None, {}

QUERIES = [
    "topic:agent-skills", "topic:claude-skills", "topic:claude-code-skills", "topic:codex-skills",
    "topic:agent-skill", "topic:claude-skill", "topic:agentskills", "topic:skill-md", "topic:anthropic-skills",
    "topic:skills-sh", "topic:openai-skills", "topic:cursor-skills", "topic:copilot-skills", "topic:gemini-cli-skills",
    "topic:claude-code-plugin", "topic:claude-plugins",
    "SKILL.md in:readme,description", "\"agent skills\" in:name,description", "\"claude skills\" in:name,description",
    "awesome skills claude in:name,description", "awesome agent skills in:name,description",
]
PAGES = int(os.environ.get("PAGES", "3"))
totals = {}
with open(os.path.join(OUT, "search_raw.jsonl"), "w") as f:
    for q in QUERIES:
        for page in range(1, PAGES + 1):
            url = "https://api.github.com/search/repositories?" + urllib.parse.urlencode(
                {"q": q, "sort": "stars", "order": "desc", "per_page": 100, "page": page})
            d, h = get(url)
            if d is None: break
            if page == 1:
                totals[q] = d.get("total_count"); print(q, d.get("total_count"), "remaining", h.get("X-RateLimit-Remaining"), flush=True)
            items = d.get("items", [])
            for it in items:
                f.write(json.dumps({"q": q, "full_name": it["full_name"], "owner_type": it["owner"]["type"],
                    "stars": it["stargazers_count"], "pushed_at": it["pushed_at"], "license": (it.get("license") or {}).get("spdx_id"),
                    "fork": it["fork"], "archived": it["archived"], "default_branch": it["default_branch"],
                    "description": (it.get("description") or "")[:200], "size_kb": it["size"], "topics": it.get("topics", [])}) + "\n")
            f.flush()
            if len(items) < 100: break
            time.sleep(6.5)
        time.sleep(6.5)
json.dump(totals, open(os.path.join(OUT, "search_totals.json"), "w"), indent=1)
print("done")
