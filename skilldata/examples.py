"""Tier H: our own inert example skills in poc/examples/<name>/files (+ expected.json).
label: malicious when expected_level is high (inert, fake hosts), else benign_assumed."""
import json
import os

from . import paths, registry, uid

EXAMPLES = os.path.join(paths.REPO_ROOT, "poc", "examples")
SOURCE_ID = "local:poc-examples"


def register(con=None, log=print):
    con = con or registry.connect()
    registry.upsert_source(con, SOURCE_ID, kind="local", url=None, tier="H", license="project-internal",
                           use_policy="ok", store_path=EXAMPLES, notes="inert examples, fake .invalid hosts")
    n = 0
    for name in sorted(os.listdir(EXAMPLES)):
        d = os.path.join(EXAMPLES, name, "files")
        if not os.path.isdir(d):
            continue
        exp = {}
        ep = os.path.join(EXAMPLES, name, "expected.json")
        if os.path.exists(ep):
            exp = json.load(open(ep, encoding="utf-8"))
        high = exp.get("expected_level") == "high"
        s = uid.scan_dir(d)
        fam = exp.get("expected_family")
        registry.upsert_skill(con, {
            "skill_uid": s["uid"], "source_id": SOURCE_ID, "source_ref": f"poc/examples/{name}",
            "store_path": d, "tier": "H", "label": "malicious" if high else "benign_assumed",
            "label_source": f"poc-example:expected_level={exp.get('expected_level')}",
            "family": fam if fam and fam != "none" else None, "license": "project-internal", "use_policy": "ok",
            "n_files": s["n_files"], "n_bytes": s["n_bytes"], "n_binary": s["n_binary"], "name": name,
            "extra": {"inert": True},
        }, commit=False)
        n += 1
    con.commit()
    registry.recompute_dups(con)
    log(f"poc examples: {n} registered (tier H)")
    return n
