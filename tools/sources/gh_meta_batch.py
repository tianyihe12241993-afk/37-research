"""Fetch repo metadata via unauthenticated search with batched repo: qualifiers (search quota, 10/min).
Usage: python3 -I gh_meta_batch.py REPOLIST OUT_JSONL"""
import json, sys, time, urllib.request, urllib.parse
inp, outp = sys.argv[1:3]
repos = [l.strip() for l in open(inp) if l.strip()]
UA = {"User-Agent": "research-survey-client", "Accept": "application/vnd.github+json"}
def get(url):
    while True:
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                h = dict(r.headers); d = json.load(r)
        except urllib.error.HTTPError as e:
            h = dict(e.headers)
            if e.code in (403, 429):
                w = max(5, int(h.get("X-RateLimit-Reset", time.time()+60)) - time.time() + 2); print("sleep", int(w), flush=True); time.sleep(w); continue
            print("HTTP", e.code, e.read()[:200], flush=True); return None
        if int(h.get("X-RateLimit-Remaining", "1")) <= 1:
            w = max(1, int(h.get("X-RateLimit-Reset", time.time()+60)) - time.time() + 2); time.sleep(w)
        return d
batches, cur = [], []
for r in repos:
    q = " ".join("repo:" + x for x in cur + [r])
    if len(q) > 240 or len(cur) >= 10: batches.append(cur); cur = []
    cur.append(r)
if cur: batches.append(cur)
with open(outp, "a") as f:
    for b in batches:
        d = get("https://api.github.com/search/repositories?" + urllib.parse.urlencode({"q": " ".join("repo:" + x for x in b), "per_page": 100}))
        got = 0
        for it in (d or {}).get("items", []):
            got += 1
            f.write(json.dumps({"full_name": it["full_name"], "owner_type": it["owner"]["type"], "stars": it["stargazers_count"],
                "pushed_at": it["pushed_at"], "license": (it.get("license") or {}).get("spdx_id"), "fork": it["fork"], "archived": it["archived"],
                "description": (it.get("description") or "")[:200], "size_kb": it["size"], "topics": it.get("topics", [])}) + "\n")
        print(len(b), got, flush=True); time.sleep(6.5)
print("done")
