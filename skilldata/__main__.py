"""CLI: python3 -m skilldata <command> (run from 37-research/).

  init                                  create the store layout and the registry schema
  status [--json] [--no-disk]           counts, ClawHub progress, errors, disk
  register github --list FILE [--fetch] [--update]
  register clawhub-legacy               re-home + register the 12-02 ClawHub run
  register examples                     poc/examples as tier H
  collect clawhub [--min-interval 1.0] [--jitter 0.3] [--limit N] [--reuse-list]
  collect datasets [--only S4,S5] [--list]
  build-views [--seed v1]
  uid DIR                               print skill_uid of a folder
"""
import argparse
import json
import sys

from . import paths


def main(argv=None):
    ap = argparse.ArgumentParser(prog="python3 -m skilldata", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init")
    st = sub.add_parser("status")
    st.add_argument("--json", action="store_true")
    st.add_argument("--no-disk", action="store_true")
    rg = sub.add_parser("register")
    rg.add_argument("what", choices=["github", "clawhub-legacy", "examples"])
    rg.add_argument("--list", default=None)
    rg.add_argument("--fetch", action="store_true", help="clone repos missing from the store")
    rg.add_argument("--update", action="store_true", help="git pull --depth 1 existing clones")
    co = sub.add_parser("collect")
    co.add_argument("what", choices=["clawhub", "datasets"])
    co.add_argument("--min-interval", type=float, default=1.0)
    co.add_argument("--jitter", type=float, default=0.3)
    co.add_argument("--limit", type=int, default=None)
    co.add_argument("--reuse-list", action="store_true")
    co.add_argument("--load-max", type=float, default=20.0)
    co.add_argument("--only", default=None)
    co.add_argument("--list", action="store_true", help="datasets: print the catalog and exit")
    bv = sub.add_parser("build-views")
    bv.add_argument("--seed", default="v1")
    u = sub.add_parser("uid")
    u.add_argument("dir")
    a = ap.parse_args(argv)

    if a.cmd == "init":
        paths.ensure_layout()
        from . import registry
        registry.connect().close()
        print(f"store ready at {paths.store_root()}")
    elif a.cmd == "status":
        from . import status
        status.show(as_json=a.json, with_disk=not a.no_disk)
    elif a.cmd == "register":
        if a.what == "github":
            from . import github
            if not a.list:
                ap.error("register github needs --list FILE")
            ok, err = github.register(a.list, fetch=a.fetch, update=a.update)
            print(f"github: {ok} skill rows written/updated, {err} repo errors")
        elif a.what == "clawhub-legacy":
            from . import clawhub
            clawhub.import_legacy()
        else:
            from . import examples
            examples.register()
    elif a.cmd == "collect":
        if a.min_interval < 0.5:
            ap.error("--min-interval below 0.5 s is not allowed (spec section 5; user 12-03 allowed faster)")
        if a.what == "clawhub":
            from . import clawhub
            r = clawhub.collect(min_interval=a.min_interval, jitter=a.jitter, limit=a.limit,
                                reuse_list=a.reuse_list, load_max=a.load_max)
            return 0 if r == "done" else 3
        from . import datasets
        if a.list:
            for d in datasets.load_catalog():
                print(f"{d['id']:4s} {d['name']:32s} {d['use_policy']:20s} {d['fetch']['method']}")
            return 0
        datasets.collect(only=a.only.split(",") if a.only else None, min_interval=a.min_interval)
    elif a.cmd == "build-views":
        from . import views
        idx = views.build(seed=a.seed)
        print(json.dumps({k: v["skills"] for k, v in idx["views"].items()}, indent=1))
    elif a.cmd == "uid":
        from . import uid
        s = uid.scan_dir(a.dir)
        print(json.dumps({k: v for k, v in s.items() if k != "entries"}, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
