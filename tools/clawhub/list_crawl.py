"""Crawl GET /api/v1/skills (sort=createdAt, limit=200) to the end. Resumable.

usage: python3 -I list_crawl.py <data_dir> all|nonsusp
  all     -> <data_dir>/meta/skills.jsonl          (full item + _fetched_at)
  nonsusp -> <data_dir>/meta/nonsuspicious_keys.jsonl (owner, slug, createdAt) with nonSuspiciousOnly=true
State: <data_dir>/meta/list_state_<mode>.json  {cursor, pages, items, done}
"""
import datetime as dt
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import chttp  # noqa: E402


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def main():
    data_dir, mode = sys.argv[1], sys.argv[2]
    meta = os.path.join(data_dir, "meta")
    os.makedirs(meta, exist_ok=True)
    out = os.path.join(meta, "skills.jsonl" if mode == "all" else "nonsuspicious_keys.jsonl")
    state_p = os.path.join(meta, f"list_state_{mode}.json")
    state = {"cursor": None, "pages": 0, "items": 0, "done": False, "started": now()}
    if os.path.exists(state_p):
        state = json.load(open(state_p))
    if state["done"]:
        print("already done", state)
        return
    while True:
        params = {"limit": 200, "sort": "createdAt"}
        if mode == "nonsusp":
            params["nonSuspiciousOnly"] = "true"
        if state["cursor"]:
            params["cursor"] = state["cursor"]
        st, j = chttp.get_json("/api/v1/skills", params)
        if st != 200:
            print(f"STOP: status {st} body {str(j)[:300]}", flush=True)
            sys.exit(2)
        t = now()
        with open(out, "a", encoding="utf-8") as f:
            for it in j.get("items", []):
                if mode == "all":
                    it["_fetched_at"] = t
                    f.write(json.dumps(it, ensure_ascii=False) + "\n")
                else:
                    f.write(json.dumps({"ownerHandle": it.get("ownerHandle"), "slug": it.get("slug"),
                                        "createdAt": it.get("createdAt")}) + "\n")
        state["pages"] += 1
        state["items"] += len(j.get("items", []))
        state["cursor"] = j.get("nextCursor")
        if not state["cursor"]:
            state["done"] = True
            state["finished"] = now()
        tmp = state_p + ".tmp"
        json.dump(state, open(tmp, "w"))
        os.replace(tmp, state_p)
        if state["pages"] % 25 == 0 or state["done"]:
            print(f"{mode} pages={state['pages']} items={state['items']} req={chttp.STATS}", flush=True)
        if state["done"]:
            break


if __name__ == "__main__":
    main()
