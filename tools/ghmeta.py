"""Fetch public GitHub repo metadata (unauthenticated, no tokens). Usage: python3 -I ghmeta.py owner/repo ..."""
import json, sys, urllib.request
def get(path):
    req = urllib.request.Request("https://api.github.com/" + path, headers={"User-Agent": "research-client", "Accept": "application/vnd.github+json"})
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return json.load(r), dict(r.headers)
    except urllib.error.HTTPError as e:
        return {"error": e.code, "body": e.read()[:300].decode("utf8","replace")}, dict(e.headers)
for full in sys.argv[1:]:
    d, h = get("repos/" + full)
    if "error" in d:
        print(json.dumps({"repo": full, "error": d["error"], "remaining": h.get("X-RateLimit-Remaining")})); continue
    lic = (d.get("license") or {}).get("spdx_id")
    print(json.dumps({"repo": d["full_name"], "stars": d["stargazers_count"], "license": lic, "size_kb": d["size"], "pushed": d["pushed_at"], "default_branch": d["default_branch"], "archived": d["archived"], "remaining": h.get("X-RateLimit-Remaining")}))
