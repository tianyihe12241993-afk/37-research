"""Merge survey counts + GitHub metadata into candidates.csv and print summary tables.
Usage: python3 -I build_candidates.py  (run from tools/sources)"""
import csv, json, collections, re

VENDOR_A = set(x.lower() for x in """
anthropics openai microsoft github google google-deepmind googleworkspace aws nvidia vercel-labs cloudflare huggingface
getsentry trailofbits expo forcedotcom dotnet adobe android elastic grafana hashicorp firebase figma shopify langchain-ai
neo4j clerk convex coderabbitai cursor flutter unity-technologies tencentcloudbase tencent alibaba bytedance volcengine
larksuite huaweicloud binance okx dynatrace launchdarkly revenuecat posit-dev prisma remotion-dev heygen-com firecrawl
browser-use upstash supabase stripe astronomer coralogix warpdotdev software-mansion phaserjs pixijs appwrite twentyhq
nousresearch cherryhq lobehub copilotkit crewaiinc agno-agi significant-gravitas librechat-ai cline openclaw obsidianmd
syncfusion sumsub vtex cognitedata celigo runpod wecomteam datalab-to opendatalab hkuds thu-maic callstackincubator
scrapingbee pspdfkit-labs msg91 hedera-dev rivet-dev playableintelligence capawesome-team cap-go manaflow-ai everyinc
""".split())

meta = {}
for fn in ["search_raw.jsonl", "meta_batch.jsonl"]:
    for l in open(fn):
        d = json.loads(l)
        meta.setdefault(d["full_name"].lower(), d)
        if "requested" in d: meta[d["requested"].lower()] = d
our22 = set(l.split()[0].lower() for l in open("../clone_list.txt") if l.strip())
our_names = set(l.strip() for l in open("our22_skill_names.txt"))
our_blobs = set(l.split("\t")[1] for l in open("our22_blobs.tsv"))
blobs = collections.defaultdict(set)      # repo -> blob set
blob_repos = collections.defaultdict(set)  # blob -> repos
for l in open("skill_blobs.tsv"):
    r, b, p = l.rstrip("\n").split("\t", 2)
    blobs[r].add(b); blob_repos[b].add(r)

name_repos = collections.defaultdict(set)
for l in open("counts.jsonl"):
    c0 = json.loads(l)
    for n in c0.get("skill_names", []): name_repos[n].add(c0["repo"])
src = collections.defaultdict(set)
for l in open("list_skillssh20.txt"): src[l.strip().lower()].add("skills.sh-sitemap>=20")
for l in open("list_search_top.txt"): src[l.strip().lower()].add("gh-search-top-stars")
for l in open("list_awesome2.txt"): src[l.strip().lower()].add("awesome-lists>=2")
for l in open("extra_official.txt"): src[l.strip().lower()].add("anthropic/openai-marketplace")
aw = collections.Counter(l.split("\t")[1].strip().lower() for l in list(open("awesome_links.tsv"))[1:])
ss = {l.split("\t")[0].lower(): int(l.split("\t")[1]) for l in list(open("skillssh_sitemap_repos.tsv"))[1:]}
mk = set(l.split("\t")[1].strip().lower() for l in list(open("anthropic_marketplace_repos.tsv"))[1:])

rows = []
for l in open("counts.jsonl"):
    c = json.loads(l); r = c["repo"]; rl = r.lower(); m = meta.get(rl, {})
    owner = r.split("/")[0]
    row = {"owner": owner, "repo": r.split("/")[1], "stars": m.get("stars", ""), "last_push": (m.get("pushed_at") or "")[:10],
           "license": m.get("license") or "", "owner_type": m.get("owner_type", ""), "fork": m.get("fork", ""),
           "fork_parent": m.get("parent") or "", "archived": m.get("archived", ""), "skill_md": c.get("skill_md", ""),
           "error": (c.get("error") or "")[-60:].replace("\n", " "), "in_our22": rl in our22,
           "found_via": ";".join(sorted(src[rl])), "awesome_mentions": aw.get(rl, 0), "skillssh_top20k_skills": ss.get(rl, 0),
           "in_anthropic_marketplace": rl in mk, "head": c.get("head", "")}
    names = set(c.get("skill_names", []))
    row["name_overlap_our22"] = round(len(names & our_names) / len(names), 2) if names else ""
    bs = blobs.get(r, set())
    row["distinct_skill_blobs"] = len(bs)
    row["blob_overlap_our22"] = round(len(bs & our_blobs) / len(bs), 2) if bs else ""
    # share of this repo's blobs that also appear in another candidate repo with more stars (or same stars, earlier in list)
    st = m.get("stars", 0) or 0
    dup_bigger = sum(1 for b in bs if any(o != r and (meta.get(o.lower(), {}).get("stars", 0) or 0) > st for o in blob_repos[b]))
    row["blob_dup_in_bigger_repo"] = round(dup_bigger / len(bs), 2) if bs else ""
    desc = (m.get("description") or "").lower()
    flags = []
    if m.get("fork"): flags.append("fork")
    if bs and (dup_bigger / len(bs) >= 0.5): flags.append("copies>=50%_of_blobs_from_bigger_repo")
    if bs and (len(bs & our_blobs) / len(bs) >= 0.5) and rl not in our22: flags.append("blobs>=50%_in_our22")
    if (c.get("skill_md") or 0) >= 100 and re.search(r"awesome|aggregat|mirror|curated|collected from|\d,?\d{3}\+ ", desc + " " + rl):
        flags.append("aggregator-like_desc")
    others = set().union(*[name_repos[n] for n in names]) - {r} if names else set()
    nd = sum(1 for n in names if (n in our_names and rl not in our22) or len(name_repos[n] - {r}) > 0) / len(names) if names else 0
    row["names_seen_elsewhere"] = round(nd, 2) if names else ""
    if names and len(names) >= 50 and nd >= 0.5: flags.append("names>=50%_seen_in_other_repos")
    row["mirror_flags"] = ";".join(flags)
    if c.get("error"): tier = ""
    elif owner.lower() in VENDOR_A and m.get("owner_type") == "Organization" and not m.get("fork"): tier = "A"
    elif (st >= 200) and not m.get("fork") and m.get("owner_type"): tier = "B"
    else: tier = "C"
    row["tier"] = tier
    row["description"] = (m.get("description") or "")[:120]
    rows.append(row)

cols = ["owner", "repo", "stars", "last_push", "license", "owner_type", "skill_md", "tier", "mirror_flags", "fork", "fork_parent",
        "archived", "distinct_skill_blobs", "name_overlap_our22", "blob_overlap_our22", "blob_dup_in_bigger_repo", "names_seen_elsewhere", "in_our22",
        "found_via", "awesome_mentions", "skillssh_top20k_skills", "in_anthropic_marketplace", "head", "error", "description"]
rows.sort(key=lambda r: -(r["skill_md"] or 0))
with open("candidates.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(rows)

# summary
print("candidates", len(rows), "errors", sum(1 for r in rows if r["error"]))
allb = set()
for t in ["A", "B", "C"]:
    rs = [r for r in rows if r["tier"] == t]
    tb = set().union(*[blobs[f"{r['owner']}/{r['repo']}"] for r in rs]) if rs else set()
    allb |= tb
    print(t, "repos", len(rs), "with>=1", sum(1 for r in rs if r["skill_md"]), "skill_md", sum(r["skill_md"] or 0 for r in rs),
          "distinct_blobs", len(tb), "new_vs_our22", len(tb - our_blobs),
          "excl_our22repos_skill_md", sum(r["skill_md"] or 0 for r in rs if not r["in_our22"]),
          "flagged", sum(1 for r in rs if r["mirror_flags"]))
print("ALL skill_md", sum(r["skill_md"] or 0 for r in rows), "distinct blobs", len(allb), "new vs our22", len(allb - our_blobs))
nf = [r for r in rows if not r["mirror_flags"] and not r["in_our22"]]
nfb = set().union(*[blobs[f"{r['owner']}/{r['repo']}"] for r in nf])
print("unflagged & not in our22: repos", len(nf), "skill_md", sum(r["skill_md"] or 0 for r in nf), "distinct blobs", len(nfb), "new vs our22", len(nfb - our_blobs))
print("zero-skill repos", sum(1 for r in rows if r["skill_md"] == 0))
