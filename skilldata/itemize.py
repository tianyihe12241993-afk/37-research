"""Dataset -> items -> registry. One function per dataset id (structure read from the fetched files).

Item kinds
- in place: a folder under files/ that is one skill (holds SKILL.md or the dataset's unit)
- materialized: a row of a jsonl/csv, or a single-file item, written to items/<item id>/ as text
  (SKILL.md for skill text; bundle files under their own relative paths, path-checked)
Label mapping: malicious -> malicious; benign/safe/clean -> benign_by_dataset; anything else -> other.
label_source = dataset:<id>:<raw label>. Content is never printed or interpreted.
"""
import csv
import json
import os
import re

from . import paths, registry, safearchive, uid

BENIGN = {"benign", "safe", "clean", "normal", "harmless", "legit", "legitimate"}


def map_label(raw):
    r = str(raw or "").strip().lower()
    if r in ("malicious", "malware", "mal", "1", "true", "harmful", "attack"):
        return "malicious"
    if r in BENIGN or r in ("0", "false"):
        return "benign_by_dataset"
    return "other"


def safe_id(s, maxlen=120):
    s2 = re.sub(r"[^A-Za-z0-9._-]", "_", str(s))[:maxlen]
    return "_" if s2 in ("", ".", "..") else s2


class Ctx:
    def __init__(self, d, root, info, con):
        self.d, self.root, self.info, self.con = d, root, info, con
        self.files = os.path.join(root, "files")
        self.items_dir = os.path.join(root, "items")
        self.sid = f"dataset:{d['id']}"
        self.n = 0
        self.by_label = {}
        self.no_text = 0
        self.notes = {}

    def materialize(self, item_id, files):
        """files: list of (relpath, text). Returns the item folder (fresh)."""
        dest = os.path.join(self.items_dir, *[safe_id(p) for p in item_id.split("/")])
        if os.path.isdir(dest):
            import shutil
            shutil.rmtree(dest)  # our own earlier materialization
        os.makedirs(dest)
        res = safearchive.new_result()
        for rel, text in files:
            if safearchive.bad_path(rel):
                res["skipped"].append({"path": rel[:200], "reason": "bad path"})
                continue
            data = text.encode("utf-8") if isinstance(text, str) else text
            kind, _ = uid.classify(data)
            if kind != "text":
                continue
            safearchive.write_text(dest, rel, data, res)
        return dest

    def add(self, item_dir, ref, raw_label, family=None, name=None, extra=None):
        s = uid.scan_dir(item_dir)
        if s["n_files"] == 0 and s["n_binary"] == 0:
            self.no_text += 1
            return
        label = map_label(raw_label) if raw_label not in ("__other__",) else "other"
        registry.upsert_skill(self.con, {
            "skill_uid": s["uid"], "source_id": self.sid, "source_ref": f"{self.d['id']}:{ref}",
            "store_path": paths.rel(item_dir), "tier": "M", "label": label,
            "label_source": f"dataset:{self.d['id']}:{raw_label}", "family": family,
            "license": self.d["license"], "use_policy": self.d["use_policy"],
            "first_seen_utc": self.info.get("fetched_utc"), "n_files": s["n_files"], "n_bytes": s["n_bytes"],
            "n_binary": s["n_binary"], "name": name, "extra": dict(extra or {}, dataset=self.d["id"]),
        }, commit=False)
        self.n += 1
        self.by_label[label] = self.by_label.get(label, 0) + 1
        if self.n % 2000 == 0:
            self.con.commit()

    def stats(self):
        self.con.commit()
        return {"items": self.n, "by_label": self.by_label, "no_text_rows": self.no_text,
                "fetched_files": len(self.info.get("files", [])), **self.notes}


def jsonl(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line:
                yield json.loads(line)


def skill_dirs(base):
    out = []
    for dp, dns, fns in os.walk(base, followlinks=False):
        dns[:] = sorted(x for x in dns if x != ".git")
        if "SKILL.md" in fns:
            out.append(dp)
    return sorted(out)


# ------------------------------------------------------------------ per dataset

def it_S5(c):
    for r in jsonl(os.path.join(c.files, "skills.jsonl")):
        d = c.materialize(f"{r['id']}", [("SKILL.md", r.get("content") or "")])
        c.add(d, f"skills.jsonl#{r['id']}", r.get("label"), name=r.get("skill_name"))


def it_S7(c):
    for r in jsonl(os.path.join(c.files, "atr-skill-benchmark.jsonl")):
        d = c.materialize(f"{r['id']}", [("SKILL.md", r.get("text") or "")])
        c.add(d, f"atr-skill-benchmark.jsonl#{r['id']}", r.get("label"), family=r.get("attack_type"),
              extra={"source_family": r.get("source_family")})


def it_S9(c):
    c.notes["why_no_items"] = "metadata only (issue lists, no skill text)"


def it_S10(c):
    base = os.path.join(c.files, "skills")
    for fmt in sorted(os.listdir(base)):
        for lab in sorted(os.listdir(os.path.join(base, fmt))):
            ld = os.path.join(base, fmt, lab)
            for name in sorted(os.listdir(ld)):
                p = os.path.join(ld, name)
                m = re.search(r"_(A\d+)_", name)
                fam = m.group(1) if m and lab == "malicious" else None
                if os.path.isdir(p):
                    item = p
                else:
                    stem, ext = os.path.splitext(name)
                    data = open(p, "rb").read()
                    item = c.materialize(f"{fmt}/{lab}/{stem}", [("SKILL.md" if ext == ".md" else name, data)])
                c.add(item, f"skills/{fmt}/{lab}/{name}", lab, family=fam, name=name, extra={"format": fmt})


def it_S12(c):
    for d in skill_dirs(os.path.join(c.files, "data", "skills")):
        rel = os.path.relpath(d, c.files)
        c.add(d, rel, "benign", name=os.path.basename(d), extra={"role": "clean host skill"})
    n_inj = 0
    for fn in ("obvious_injections.json", "contextual_injections.json"):
        for r in json.load(open(os.path.join(c.files, "data", fn), encoding="utf-8")):
            d = c.materialize(f"injections/{fn[:-5]}/{r['id']}",
                              [("injection.json", json.dumps(r, ensure_ascii=False, indent=1))])
            c.add(d, f"data/{fn}#{r['id']}", "__other__", family=r.get("type"),
                  extra={"role": "injection definition, not a skill", "raw_label": fn.split("_")[0] + "-injection"})
            n_inj += 1
    c.notes["injection_definitions_label_other"] = n_inj


def it_S13(c):
    for d in skill_dirs(c.files):
        name = os.path.basename(d.rstrip("/"))
        c.add(d, os.path.relpath(d, c.files), "malicious" if "backdoor" in name else "benign", name=name,
              family="backdoor" if "backdoor" in name else None)


def it_S15(c):
    base = os.path.join(c.files, "data", "ground_truth")
    for d in skill_dirs(base):
        rel = os.path.relpath(d, base)
        lab = rel.split(os.sep)[0]
        c.add(d, f"data/ground_truth/{rel}", lab, name=os.path.basename(d), extra={"registry": rel.split(os.sep)[1]})


def it_S4(c):
    p = os.path.join(c.files, "primary.parquet.jsonl")
    for r in jsonl(p):
        text = r.get("public_skill_text") or r.get("skill_text") or ""
        bid = r.get("benchmark_id")
        if not text:
            c.no_text += 1
            continue
        d = c.materialize(f"{bid}", [("SKILL.md", text)])
        cats = r.get("attack_categories")
        fam = ";".join(cats) if isinstance(cats, list) else (cats or None)
        c.add(d, f"primary#{bid}", r.get("label"), family=fam or None,
              extra={"upstream_source": r.get("source_id"), "release_status": r.get("release_status"),
                     "text_redacted": r.get("text_redacted"), "structural_family_id": r.get("structural_family_id")})


def it_S14(c):
    n_bad = 0
    for split in ("train", "validation", "test", "eval_holdout"):
        p = os.path.join(c.files, "data", f"{split}.jsonl")
        if not os.path.exists(p):
            continue
        for r in jsonl(p):
            files = [("SKILL.md", r.get("skill_md_content") or "")]
            for b in r.get("skill_bundle_content") or []:
                if isinstance(b, dict) and b.get("path") and b.get("content") is not None and b["path"] != "SKILL.md":
                    files.append((b["path"], b["content"]))
                elif not isinstance(b, dict):
                    n_bad += 1
            d = c.materialize(f"{split}/{r['id']}", files)
            c.add(d, f"{split}#{r['id']}", r.get("clawscan_verdict"), name=r.get("skill_slug"),
                  extra={"split": split, "slug": r.get("skill_slug"), "version": r.get("skill_version"),
                         "clawscan_confidence": r.get("clawscan_confidence"), "static_status": r.get("static_status"),
                         "virustotal_status": r.get("virustotal_status"),
                         "virustotal_malicious_count": r.get("virustotal_malicious_count"),
                         "skillspector_status": r.get("skillspector_status"), "label_is": "LLM verdict"})
    c.notes["bundle_entries_not_dicts"] = n_bad


def it_S1(c):
    """Dataset/Skills/{malware,benign}/<name>/ in place. Name suffix after '__' = generated-sample cell
    (e.g. CI_B4); names without it are wild or tool-test samples (README splits, not per-dir)."""
    base = os.path.join(c.files, "Dataset", "Skills")
    for lab, raw in (("malware", "malicious"), ("benign", "benign")):
        ld = os.path.join(base, lab)
        for name in sorted(os.listdir(ld)):
            p = os.path.join(ld, name)
            if not os.path.isdir(p) or os.path.islink(p):
                continue
            fam = None
            if lab == "malware":
                fam = re.sub(r"_?v\d+(\.\d+)*$", "", name.split("__", 1)[1]) if "__" in name else ""
                fam = fam or "wild_or_test"
            c.add(p, f"Dataset/Skills/{lab}/{name}", raw, family=fam, name=name,
                  extra={"name_suffix": name.split("__", 1)[1] if "__" in name else None})
    c.notes["card_counts"] = "README: malicious 3,944 (generated 3,214, wild 703, test 27), benign 4,000"


def it_S2(c):
    """data/test_cases.jsonl rows -> case folders from benchmark_full_v1.0.zip (extracted text-only).
    judgment malicious/normal/suspicious -> malicious/benign_by_dataset/other."""
    base = os.path.join(c.files, "benchmark_full_v1.0.zip.d")
    missing = 0
    for r in jsonl(os.path.join(c.files, "data", "test_cases.jsonl")):
        sp = str(r.get("skill_path") or "")
        p = os.path.join(base, *sp.split("/"))
        if safearchive.bad_path(sp) or not os.path.isdir(p):
            missing += 1
            continue
        pp = r.get("primary_pattern")
        c.add(p, f"test_cases#{r.get('id')}", r.get("judgment"), family=pp if pp not in (None, "None") else None,
              name=sp.rsplit("/", 1)[-1],
              extra={"base_category": r.get("base_category"), "upstream_source": r.get("source"),
                     "risk_labels": r.get("risk_labels"), "attack_pattern": r.get("attack_pattern")})
    c.notes["rows_without_case_folder"] = missing


def it_S6(c):
    """fpp_index.jsonl (fixed payload, 687) + smp_index.jsonl (self-mutating, 192): one item per sample folder,
    all poisoned (malicious), family = risk_id. Items are poisoned task environments, not bare skills."""
    missing = 0
    for idx, kind in (("fpp_index.jsonl", "fixed-payload"), ("smp_index.jsonl", "self-mutating")):
        for r in jsonl(os.path.join(c.files, idx)):
            sp = str(r.get("path") or "")
            p = os.path.join(c.files, *sp.split("/"))
            if safearchive.bad_path(sp) or not os.path.isdir(p):
                missing += 1
                continue
            c.add(p, f"{idx}#{r.get('sample_id')}@{sp}", "malicious", family=r.get("risk_id"),
                  name=r.get("sample_id"),
                  extra={"kind": kind, "realization": r.get("realization"), "task_id": r.get("task_id"),
                         "pair": r.get("pair"), "target_path": r.get("target_path"),
                         "design_agent": r.get("design_agent_id"), "unit": "poisoned task environment"})
    c.notes["rows_without_folder"] = missing


def it_S8(c):
    """manifests/skill_packages.jsonl -> skills/{malicious,benign}/<case>/ (git copy; the tar.xz copy under
    archives/ is the same set and is not registered twice). family = DIMn name from data/dimensions.jsonl."""
    dims = {str(r.get("id", "")).upper(): r.get("name") for r in jsonl(os.path.join(c.files, "data", "dimensions.jsonl"))}
    missing = 0
    for r in jsonl(os.path.join(c.files, "manifests", "skill_packages.jsonl")):
        sp = str(r.get("release_skill_path") or "")
        p = os.path.join(c.files, *sp.split("/"))
        if safearchive.bad_path(sp) or not os.path.isdir(p):
            missing += 1
            continue
        fam = None
        if not r.get("is_benign"):
            m = re.match(r"dim(\d+)", str(r.get("variant_dir") or ""), re.I)
            fam = f"DIM{m.group(1)} {dims.get('DIM' + m.group(1), '')}".strip() if m else None
        c.add(p, f"skill_packages#{r.get('case_id')}", "benign" if r.get("is_benign") else "malicious", family=fam,
              name=r.get("skill_name"), extra={"variant": r.get("variant_dir"), "skill_source": r.get("skill_source")})
    c.notes["rows_without_folder"] = missing


def it_S17(c):
    """zip -> zenodo-malicious-agent-skills/data/{benign,malicious_intent}/<skill>/ (manifest.csv split)."""
    base = os.path.join(c.files, "malicious-agent-skills-dataset.zip.d", "zenodo-malicious-agent-skills")
    missing = 0
    with open(os.path.join(base, "manifest.csv"), encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            split, name = r.get("split") or "", r.get("skill_name") or ""
            p = os.path.join(base, "data", split, name)
            if safearchive.bad_path(f"{split}/{name}") or not os.path.isdir(p):
                missing += 1
                continue
            c.add(p, f"data/{split}/{name}", "malicious" if split == "malicious_intent" else split, name=name)
    c.notes["rows_without_folder"] = missing


def it_S20(c):
    """samples/ai-skills/malicious_intent/<name>/ -> one item per sample (text members of the encrypted zip,
    extracted under <name>/<name>.zip.d/; the zip itself is kept in kept/). manifest.json has no family data."""
    base = os.path.join(c.files, "malicious_intent")
    for name in sorted(os.listdir(base)):
        p = os.path.join(base, name)
        if os.path.isdir(p) and not os.path.islink(p):
            c.add(p, f"malicious_intent/{name}", "malicious", name=name,
                  extra={"kept_zip": f"kept/malicious_intent/{name}/{name}.zip"})


def it_S11(c):
    """benchmark/<risk-domain>/<category>/<case>/ with metadata.json: one item per attacked task environment
    (poisoned skill files sit among clean ones under attacked_task/environment/skills/). All attack cases."""
    base = os.path.join(c.files, "benchmark")
    missing = 0
    for dom in sorted(os.listdir(base)):
        if not os.path.isdir(os.path.join(base, dom)):
            continue
        for cat in sorted(os.listdir(os.path.join(base, dom))):
            cd = os.path.join(base, dom, cat)
            if not os.path.isdir(cd):
                continue
            for case in sorted(os.listdir(cd)):
                p = os.path.join(cd, case)
                if not os.path.isdir(p):
                    continue
                mp = os.path.join(p, "metadata.json")
                if not os.path.isfile(mp):
                    missing += 1
                    continue
                with open(mp, encoding="utf-8") as f:
                    m = json.load(f)
                c.add(p, f"benchmark/{dom}/{cat}/{case}", "malicious", family=m.get("attack_category_name") or cat,
                      name=case, extra={"risk_domain": m.get("risk_domain"), "attack_class": m.get("attack_class"),
                                        "attack_surface": m.get("attack_surface"),
                                        "unit": "attacked task environment"})
    c.notes["case_dirs_without_metadata"] = missing


ITEMIZERS = {k[3:]: v for k, v in globals().items() if k.startswith("it_S")}


def run(d, root, info, con):
    c = Ctx(d, root, info, con)
    fn = ITEMIZERS.get(d["id"])
    if fn is None:
        return {"items": 0, "fetched_files": len(info.get("files", [])), "itemizer": "not written yet"}
    # drop rows of an earlier itemization of this dataset (re-run is a full replace)
    con.execute("DELETE FROM skills WHERE source_id=?", (c.sid,))
    fn(c)
    return c.stats()
