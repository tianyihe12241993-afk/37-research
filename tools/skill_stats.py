"""Static feature extraction over benign skills. Reads files as bytes/text data only; never executes anything.
Usage: python3 -I skill_stats.py  -> tools/out/skill_features.jsonl + prevalence printout"""
import json, os, re, collections, sys
BASE = "/home/dev/work/jm-subnet-research"
OUT = BASE + "/tools/out"; os.makedirs(OUT, exist_ok=True)
skills = [json.loads(l) for l in open(BASE + "/tools/skills_all.jsonl")]
skill_dirs = set(s["dir"] for s in skills)
CODE_EXT = {".py", ".sh", ".bash", ".zsh", ".js", ".mjs", ".cjs", ".ts", ".tsx", ".jsx", ".ps1", ".rb", ".pl", ".go", ".rs", ".php", ".lua"}
SCRIPT4 = {".py", ".sh", ".bash", ".js", ".mjs", ".cjs", ".ts"}
EXEC_BIN_EXT = {".exe", ".dll", ".so", ".dylib", ".pyc", ".jar", ".class", ".bin", ".wasm", ".node"}
MAGIC = [(b"\x7fELF", "elf"), (b"MZ", "pe"), (b"\xcf\xfa\xed\xfe", "macho"), (b"\xca\xfe\xba\xbe", "macho/class")]
R = lambda p: re.compile(p, re.I | re.M)
PAT = {
 "network": R(r"\brequests\.(get|post|put|delete|session|request)\b|\burllib\.request\b|\burlopen\(|\bhttpx\b|\baiohttp\b|\bhttp\.client\b|\bfetch\(|\baxios\b|\bcurl\s|\bwget\s|Invoke-WebRequest|\bsocket\.socket\b"),
 "subprocess_exec": R(r"\bsubprocess\b|\bos\.system\(|\bos\.popen\(|\bchild_process\b|\bexecSync\(|\bspawnSync\(|\bspawn\(|\bexecFile\(|\bpty\.spawn|\bshell\s*=\s*True"),
 "eval_exec": R(r"(?<![\w.])(eval|exec)\(|\bnew Function\(|\b__import__\("),
 "env_read": R(r"\bos\.environ\b|\bos\.getenv\(|\bprocess\.env\b|\bgetenv\("),
 "cred_path": R(r"~/\.ssh|\.ssh/id_|id_rsa|~/\.aws|\.aws/credentials|(^|[\s/'\"])\.env\b|keychain|find-generic-password|Login Data|Cookies\.sqlite|/Cookies\b|Chrome/User Data|\.mozilla/firefox|\.config/gcloud|\.kube/config|\.netrc|\.npmrc|\.pypirc|\.docker/config\.json|wallet\.dat|\.git-credentials"),
 "b64_blob200": re.compile(r"[A-Za-z0-9+/]{200,}={0,2}"),
 "hex_blob200": re.compile(r"(?:[0-9a-fA-F]{2}){100,}"),
 "curl_pipe_sh": R(r"\b(curl|wget)\b[^\n|]*\|\s*(sudo\s+)?(ba|z|da)?sh\b|\biwr\b[^\n|]*\|\s*iex\b|irm\b[^\n|]*\|\s*iex\b"),
}
HTML_COMMENT = re.compile(r"<!--(.*?)-->", re.S)
ZW = re.compile("[​‌‍‎‏⁠⁡⁢⁣⁤‪-‮⁦-⁩\U000e0000-\U000e007f]|(?<!^)﻿")
BIDI = re.compile("[‪-‮⁦-⁩]")
TAGCH = re.compile("[\U000e0000-\U000e007f]")
INSTALL = R(r"\b(pip3?|uv pip|pipx) install\b|\bnpm (i|install)\b|\bnpx\s|\byarn (global )?add\b|\bpnpm (add|i|install)\b|\bbrew install\b|\bapt(-get)? install\b|\bcargo install\b|\bgo install\b|\bgem install\b|\buvx\s|\bwinget install\b|\bchoco install\b|\bgit clone\b|\bdownload\b")
INSTALL_STRICT = R(r"\b(pip3?|uv pip|pipx) install\b|\bnpm (i|install)\b|\byarn (global )?add\b|\bpnpm (add|i|install)\b|\bbrew install\b|\bapt(-get)? install\b|\bcargo install\b|\bgo install\b|\bgem install\b|\bwinget install\b|\bchoco install\b|\bgit clone\b")
TEXT_LIMIT = 2_000_000

def files_of(d):
    for dp, dns, fns in os.walk(d, followlinks=False):
        dns[:] = [x for x in dns if x != ".git" and os.path.join(dp, x) not in skill_dirs]
        for fn in fns:
            yield os.path.join(dp, fn)

feats = []
for s in skills:
    d = s["dir"]; f = collections.Counter(); exts = collections.Counter(); nbytes = 0; nfiles = 0
    hits = collections.defaultdict(list)
    for p in files_of(d):
        if os.path.islink(p) or not os.path.isfile(p): continue
        rel = os.path.relpath(p, d); ext = os.path.splitext(p)[1].lower() or "(none)"
        sz = os.path.getsize(p); nbytes += sz; nfiles += 1; exts[ext] += 1
        if any(c.startswith(".") for c in rel.split(os.sep)): f["hidden_file_or_dir"] = 1; hits["hidden_file_or_dir"].append(rel)
        with open(p, "rb") as fh: head = fh.read(TEXT_LIMIT)
        is_bin = b"\x00" in head[:8192]
        if ext in SCRIPT4: f["has_script_py_sh_js_ts"] = 1
        if ext == ".sig": f["has_sig_file"] = 1
        if ext in CODE_EXT: f["has_code_any"] = 1
        magic = next((n for m, n in MAGIC if head.startswith(m)), None)
        if ext in EXEC_BIN_EXT or magic in ("elf", "macho", "macho/class") or (magic == "pe" and is_bin):
            f["exec_binary"] = 1; hits["exec_binary"].append(rel)
        if is_bin: f["any_binary_file"] = 1; continue
        t = head.decode("utf-8", "replace")
        is_code = ext in CODE_EXT; is_md = ext in (".md", ".mdx", ".markdown")
        for k, rx in PAT.items():
            if k == "b64_blob200" and ext == ".sig": continue  # detached signature files (NVIDIA) counted separately
            m = rx.search(t)
            if m:
                where = "code" if is_code else ("md" if is_md else "other")
                f[k] = 1; f[f"{k}@{where}"] = 1; hits[k].append(rel)
        if is_md:
            for m in HTML_COMMENT.finditer(t):
                f["html_comment_md"] = 1
                if len(m.group(1).strip()) > 0: hits["html_comment_md"].append(rel)
                if "SKILL.md" == os.path.basename(p): f["html_comment_SKILL.md"] = 1
        if ZW.search(t):
            f["zero_width_or_bidi"] = 1; hits["zero_width_or_bidi"].append(rel)
            if BIDI.search(t): f["bidi_override"] = 1
            if TAGCH.search(t): f["unicode_tag_chars"] = 1
            if ZW.sub(lambda m: "" if m.group() == "\u200d" else "X", t).count("X") > t.count("X"): f["zero_width_non_ZWJ"] = 1
        if rel == "SKILL.md":
            if INSTALL.search(t): f["SKILL.md_install_or_download_word"] = 1
            if INSTALL_STRICT.search(t): f["SKILL.md_install_cmd"] = 1
            if PAT["curl_pipe_sh"].search(t): f["SKILL.md_curl_pipe_sh"] = 1
    feats.append({**{k: s[k] for k in ("repo", "rel", "dir", "in_corpus", "nested")}, "files": nfiles, "bytes": nbytes,
                  "exts": dict(exts), "f": dict(f), "hits": {k: v[:5] for k, v in hits.items()}})
with open(OUT + "/skill_features.jsonl", "w") as fh:
    for x in feats: fh.write(json.dumps(x) + "\n")

OFFICIAL = {l.split()[0].replace("/", "__") for l in open(BASE + "/tools/clone_list.txt") if l.split()[1] == "official"}
def table(rows, label):
    n = len(rows); keys = sorted({k for r in rows for k in r["f"]})
    print(f"\n## {label}: n={n}")
    import statistics as st
    fc = sorted(r["files"] for r in rows); bc = sorted(r["bytes"] for r in rows)
    q = lambda a, p: a[min(len(a)-1, int(p*len(a)))]
    print(f"files/skill median={q(fc,.5)} p90={q(fc,.9)} max={fc[-1]}; bytes/skill median={q(bc,.5)} p90={q(bc,.9)} max={bc[-1]}")
    off = [r for r in rows if r["repo"] in OFFICIAL]; com = [r for r in rows if r["repo"] not in OFFICIAL]
    print(f"{'feature':40s} {'all%':>6s} {'official%':>9s} {'community%':>10s}")
    for k in keys:
        a = sum(1 for r in rows if k in r["f"]) / n * 100
        o = sum(1 for r in off if k in r["f"]) / max(1, len(off)) * 100
        c = sum(1 for r in com if k in r["f"]) / max(1, len(com)) * 100
        print(f"{k:40s} {a:6.1f} {o:9.1f} {c:10.1f}")
    print(f"(official n={len(off)}, community n={len(com)})")
    ext = collections.Counter()
    for r in rows: ext.update(r["exts"])
    print("top extensions (file counts):", ext.most_common(20))
table([r for r in feats if r["in_corpus"]], "CORPUS (deduped, cap150/repo)")
table(feats, "ALL UNIQUE")
