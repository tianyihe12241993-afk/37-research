"""Count <loc> entries in sitemap files and distinct owner/repo prefixes. Usage: python3 -I count_sitemap.py URL..."""
import sys, urllib.request, re, collections, json
for url in sys.argv[1:]:
    req = urllib.request.Request(url, headers={"User-Agent": "research-survey-client"})
    with urllib.request.urlopen(req, timeout=120) as r: b = r.read().decode("utf8", "replace")
    locs = re.findall(r"<loc>([^<]+)</loc>", b)
    paths = [re.sub(r"^https?://[^/]+/", "", l) for l in locs]
    depth = collections.Counter(p.count("/") for p in paths)
    repos = collections.Counter("/".join(p.split("/")[:2]) for p in paths if p.count("/") >= 2)
    print(json.dumps({"url": url, "bytes": len(b), "locs": len(locs), "depth": dict(depth), "distinct_owner_repo": len(repos), "top_repos": repos.most_common(15), "sample": paths[:3]}))
