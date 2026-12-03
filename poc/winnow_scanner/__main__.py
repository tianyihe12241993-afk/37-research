"""Local runner: python -m winnow_scanner scan PATH [--json-lines | --signals | --format sarif]

PATH is a folder or a .zip file. Every folder holding a SKILL.md is scanned as
one skill. With --json-lines, stdout gets one JSON report per skill per line;
with --signals, one JSON line per skill with its L2 signal list
({"skill", "name", "capabilities", "flags", "signals": [{rule, kind, target,
span, via, context, detail}]}, not part of the report schema); otherwise one
short text line per skill. With --format sarif, stdout gets one SARIF 2.1.0 log
(one result per finding; artifact URIs are prefixed with the skill folder when
PATH holds several skills). Skills rejected by intake print
{"skill": <relative dir>, "error": {"code", "message"}} and the run continues.
A summary goes to stderr. Exit codes: 0 done, 1 an internal error happened in
at least one skill (traceback on stderr), 2 usage error.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
import traceback
import unicodedata
from datetime import datetime, timezone

from . import collect, engine, signals
from .errors import IntakeError

_CROCKFORD = "0123456789ABCDEFGHJKMNPQRSTVWXYZ"


def new_ulid(now_ms: int | None = None, rand: bytes | None = None) -> str:
    """26-character ULID: 48-bit milliseconds + 80 random bits, Crockford base32."""
    if now_ms is None:
        now_ms = time.time_ns() // 1_000_000
    if rand is None:
        rand = os.urandom(10)
    value = ((now_ms & ((1 << 48) - 1)) << 80) | int.from_bytes(rand[:10], "big")
    out = []
    for _ in range(26):
        out.append(_CROCKFORD[value & 31])
        value >>= 5
    return "".join(reversed(out))


def new_scan_id() -> str:
    return "scn_" + new_ulid()


def utc_now_rfc3339() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _terminal_safe(s: str) -> str:
    """Show control and invisible characters as escapes, never raw."""
    return "".join(
        f"\\u{ord(c):04x}" if unicodedata.category(c) in ("Cc", "Cf", "Cs", "Zl", "Zp") else c
        for c in s
    )


def _skill_label(rel_dir: str) -> str:
    return rel_dir if rel_dir else "."


def _emit(obj: dict) -> None:
    # ensure_ascii keeps untrusted text from reaching the terminal raw
    sys.stdout.write(json.dumps(obj, ensure_ascii=True, sort_keys=False) + "\n")


def signals_line(label: str, analysis) -> dict:
    b = analysis.bundle
    from .report import CAPABILITY_ORDER
    return {
        "skill": label,
        "name": b.skill_name,
        "capabilities": [c for c in CAPABILITY_ORDER if c in b.capabilities],
        "flags": sorted(b.flags),
        "signals": [signals.signal_to_dict(s) for s in analysis.signals],
    }


def run_scan(path: str, json_lines: bool, show_signals: bool = False, sarif: bool = False) -> int:
    started = time.perf_counter()
    try:
        refs, info = collect.find_skills(path)
    except IntakeError as e:
        _emit({"skill": ".", "error": e.to_dict()})
        print(f"summary: archive rejected ({e.code})", file=sys.stderr)
        return 0
    except (FileNotFoundError, ValueError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 2

    errors: dict[str, int] = {}
    reports = 0
    crashes = 0
    times_ms: list[tuple[float, str]] = []
    sarif_reports: list[dict] = []
    for ref in refs:
        label = _skill_label(ref.rel_dir)
        t0 = time.perf_counter()
        try:
            si = ref.load()
            if show_signals:
                analysis = engine.analyze(si.files, withheld=si.withheld, skipped=si.skipped)
            else:
                report = engine.scan(
                    si.files, scan_id=new_scan_id(), created_at=utc_now_rfc3339(),
                    withheld=si.withheld, skipped=si.skipped,
                )
        except IntakeError as e:
            times_ms.append(((time.perf_counter() - t0) * 1000, label))
            errors[e.code] = errors.get(e.code, 0) + 1
            if json_lines or show_signals:
                _emit({"skill": label, "error": e.to_dict()})
            elif sarif:
                print(f"intake error {e.code} in skill {_terminal_safe(label)}", file=sys.stderr)
            else:
                print(f"ERROR  {e.code:<11} {_terminal_safe(label)}: {e.message}")
            continue
        except Exception:
            times_ms.append(((time.perf_counter() - t0) * 1000, label))
            crashes += 1
            print(f"internal error in skill {_terminal_safe(label)}", file=sys.stderr)
            traceback.print_exc(file=sys.stderr)
            if json_lines or show_signals:
                _emit({"skill": label, "error": {"code": "internal", "message": "Scanner failure."}})
            continue
        times_ms.append(((time.perf_counter() - t0) * 1000, label))
        reports += 1
        if show_signals:
            _emit(signals_line(label, analysis))
        elif sarif:
            report["_skill"] = label if len(refs) > 1 else "."
            sarif_reports.append(report)
        elif json_lines:
            _emit(report)
        else:
            inp = report["input"]
            print(
                f"{report['level']:<6} risk={report['verdict']['risk']:.2f} "
                f"files={inp['file_count']} skipped={len(inp['skipped'])} "
                f"{_terminal_safe(label)}"
            )

    if sarif:
        from .report import to_sarif
        _emit(to_sarif(sarif_reports))
    total_ms = (time.perf_counter() - started) * 1000
    slowest = max(times_ms) if times_ms else (0.0, "-")
    print(
        f"summary: skills={len(refs)} reports={reports} "
        f"intake_errors={json.dumps(dict(sorted(errors.items())))} crashes={crashes} "
        f"unsafe_zip_entries={info.get('unsafe_zip_entries', 0)} "
        f"per_skill_ms_total={sum(t for t, _ in times_ms):.0f} "
        f"per_skill_ms_max={slowest[0]:.0f} ({_terminal_safe(slowest[1])}) "
        f"wall_ms={total_ms:.0f}",
        file=sys.stderr,
    )
    return 1 if crashes else 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="python -m winnow_scanner")
    sub = parser.add_subparsers(dest="command", required=True)
    p_scan = sub.add_parser("scan", help="scan every skill under a folder or in a .zip")
    p_scan.add_argument("path")
    mode = p_scan.add_mutually_exclusive_group()
    mode.add_argument("--json-lines", action="store_true", help="one JSON report per line")
    mode.add_argument("--signals", action="store_true",
                      help="one JSON line per skill with its signal list (not a report)")
    mode.add_argument("--format", choices=("text", "json-lines", "sarif"), default="text",
                      help="output format (sarif: one SARIF 2.1.0 log for all skills)")
    args = parser.parse_args(argv)
    if args.command == "scan":
        return run_scan(args.path, args.json_lines or args.format == "json-lines",
                        args.signals, args.format == "sarif")
    return 2


if __name__ == "__main__":
    sys.exit(main())
