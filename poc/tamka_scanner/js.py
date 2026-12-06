"""L1 JS / TS reader: line patterns (no parser, no execution).

fetch( with a non-GET method, axios.post/put, http(s).request, child_process,
eval / new Function, process.env secrets, fs reads of secret paths and writes
to startup files or outside the working folder. A small file-wide taint set
(variables assigned from a secret) marks sends that carry a secret.
"""

from __future__ import annotations

import re

from . import patterns as P
from .hits import Hit
from .shell import analyze_line

WINDOW_LINES = 15
WINDOW_CHARS = 4000
MAX_TAINTED = 20

_FETCH_RE = re.compile(r"(?<![\w.$])fetch\s*\(")
_METHOD_RE = re.compile(r"""(?i)method\s*:\s*['"`]?(post|put|patch|delete|get|head)\b""")
_AXIOS_RE = re.compile(r"\baxios\s*(?:\.\s*(get|post|put|patch|delete|head|request)\s*)?\(")
_HTTP_REQ_RE = re.compile(r"\bhttps?\s*\.\s*(request|get)\s*\(")
_OTHER_SEND_RE = re.compile(r"\b(?:got|ky|superagent|needle|request)\s*\.\s*(post|put|patch)\s*\(")
_BEACON_RE = re.compile(r"\bnavigator\s*\.\s*sendBeacon\s*\(")
_XHR_RE = re.compile(r"""\.open\s*\(\s*['"](POST|PUT|PATCH)['"]""")
_CP_IMPORT_RE = re.compile(r"""(?:require\s*\(\s*|from\s+|import\s+)['"](?:node:)?child_process['"]""")
_CP_ALIAS_RE = re.compile(
    r"""(?:const|let|var)\s+([A-Za-z_$][\w$]{0,63})\s*=\s*require\s*\(\s*['"](?:node:)?child_process|"""
    r"""import\s+\*\s+as\s+([A-Za-z_$][\w$]{0,63})\s+from\s+['"](?:node:)?child_process|"""
    r"""import\s+([A-Za-z_$][\w$]{0,63})\s+from\s+['"](?:node:)?child_process""")
_CP_CALL_RE = re.compile(r"(?<![\w.$])(exec|execSync|spawn|spawnSync|execFile|execFileSync|fork)\s*\(")
_CP_METHOD_RE = re.compile(r"([A-Za-z_$][\w$]{0,63})\s*\.\s*(exec|execSync|spawn|spawnSync|execFile|execFileSync|fork)\s*\(")
_RUNTIME_SHELL_RE = re.compile(r"\b(?:Bun\s*\.\s*spawn(?:Sync)?|Deno\s*\.\s*(?:Command|run))\s*\(")
_EVAL_RE = re.compile(r"(?<![\w.$])eval\s*\(")
_NEW_FUNC_RE = re.compile(r"\bnew\s+Function\s*\(")
_VM_RE = re.compile(r"\bvm\s*\.\s*(?:runInNewContext|runInThisContext|runInContext|Script)\b")
_ENV_DOT_RE = re.compile(r"\b(?:process\.env|Bun\.env|import\.meta\.env)\s*\.\s*([A-Za-z_][A-Za-z0-9_]{0,127})")
_ENV_IDX_RE = re.compile(r"""\b(?:process\.env|Bun\.env|import\.meta\.env)\s*\[\s*['"`]([A-Za-z_][A-Za-z0-9_]{0,127})['"`]\s*\]""")
_DENO_ENV_RE = re.compile(r"""\bDeno\.env\.get\s*\(\s*['"`]([A-Za-z_][A-Za-z0-9_]{0,127})['"`]""")
_ENV_ALL_RE = re.compile(r"JSON\s*\.\s*stringify\s*\(\s*process\.env\b|Object\s*\.\s*(?:keys|entries|values)\s*\(\s*process\.env\b")
_FS_READ_RE = re.compile(r"\b(?:readFileSync|readFile|createReadStream)\s*\(")
_FS_WRITE_RE = re.compile(r"\b(?:writeFileSync|writeFile|appendFileSync|appendFile|createWriteStream)\s*\(")
_STR_RE = re.compile(r"'([^'\n]{0,300})'" + r'|"([^"\n]{0,300})"' + r"|`([^`\n]{0,300})`")
_ASSIGN_RE = re.compile(r"(?:const|let|var)\s+([A-Za-z_$][\w$]{0,63})\s*=")
_HOME_HINTS = ("os.homedir()", "homedir()", "process.env.HOME", "process.env.USERPROFILE")


def _strings(line: str) -> list[str]:
    if "'" not in line and '"' not in line and "`" not in line:
        return []
    return [m.group(1) or m.group(2) or m.group(3) or "" for m in _STR_RE.finditer(line)][:20]


def _path_in(line: str) -> str | None:
    parts = [s for s in _strings(line) if s]
    if not parts:
        return None
    home = any(h in line for h in _HOME_HINTS)
    path = "/".join(parts)
    return ("~/" + path) if home and not path.startswith(("~", "/")) else path


def _window(lines: list[str], i: int) -> str:
    out, size = [], 0
    for k in range(i, min(len(lines), i + WINDOW_LINES)):
        out.append(lines[k])
        size += len(lines[k])
        if size > WINDOW_CHARS:
            break
    return "\n".join(out)[:WINDOW_CHARS]


def _target(window_lines: list[str]) -> str | None:
    for line in window_lines[:3]:
        for u in P.find_urls(line):
            h = P.host_of_url(u)
            if h:
                return h
    return None


def _secret_env_names(line: str) -> list[str]:
    if "env" not in line:
        return []
    names = [m.group(1) for m in _ENV_DOT_RE.finditer(line)]
    names += [m.group(1) for m in _ENV_IDX_RE.finditer(line)]
    if "Deno" in line:
        names += [m.group(1) for m in _DENO_ENV_RE.finditer(line)]
    return [n for n in names if P.is_secret_env_name(n)]


def read_js(lines: list[str], first_line: int = 1) -> list[Hit]:
    hits: list[Hit] = []

    def hit(i, kind, variant, target=None, end=None, **detail):
        detail = {k: v for k, v in detail.items() if v is not None}
        n = first_line + i
        hits.append(Hit(kind, variant, n, first_line + (end if end is not None else i), "js",
                        target=target, detail=detail))

    cp_imported = any("child_process" in line and _CP_IMPORT_RE.search(line) for line in lines)
    cp_aliases: set[str] = set()
    tainted: set[str] = set()
    for line in lines:
        if "child_process" in line:
            for m in _CP_ALIAS_RE.finditer(line):
                cp_aliases.add(m.group(1) or m.group(2) or m.group(3))
        if len(tainted) < MAX_TAINTED and ("env" in line or "readFile" in line):
            m = _ASSIGN_RE.search(line)
            if m and (_secret_env_names(line) or (_FS_READ_RE.search(line) and
                                                  P.classify_secret_path(_path_in(line) or ""))):
                tainted.add(m.group(1))
    taint_res = [re.compile(r"(?<![\w$])" + re.escape(t) + r"(?![\w$])") for t in sorted(tainted)]

    cp_calls = 0
    for i, line in enumerate(lines):
        s = line.strip()
        if not s or s.startswith(("//", "*", "/*")):
            continue
        # network
        net = None
        if "fetch" in line and _FETCH_RE.search(line):
            win = _window(lines, i)
            m = _METHOD_RE.search(win)
            method = m.group(1).lower() if m else "get"
            net = ("net-send" if method in ("post", "put", "patch", "delete") else "net-fetch",
                   "fetch-" + method)
        elif "axios" in line:
            m = _AXIOS_RE.search(line)
            if m:
                verb = (m.group(1) or "").lower()
                if verb in ("", "request"):
                    mm = _METHOD_RE.search(_window(lines, i))
                    verb = mm.group(1).lower() if mm else "get"
                net = ("net-send" if verb in ("post", "put", "patch", "delete") else "net-fetch",
                       "axios-" + verb)
        if net is None and "http" in line:
            m = _HTTP_REQ_RE.search(line)
            if m:
                if m.group(1) == "get":
                    net = ("net-fetch", "http-get")
                else:
                    mm = _METHOD_RE.search(_window(lines, i))
                    verb = mm.group(1).lower() if mm else "get"
                    net = ("net-send" if verb in ("post", "put", "patch", "delete") else "net-fetch",
                           "http-request-" + verb)
        if net is None:
            m = _OTHER_SEND_RE.search(line)
            if m:
                net = ("net-send", "lib-" + m.group(1).lower())
            elif "sendBeacon" in line and _BEACON_RE.search(line):
                net = ("net-send", "beacon")
            elif ".open" in line and _XHR_RE.search(line):
                net = ("net-send", "xhr")
        if net:
            win = _window(lines, i)
            win_lines = win.split("\n")
            detail = {}
            carried = None
            for k, wl in enumerate(win_lines):
                if _secret_env_names(wl) or any(r.search(wl) for r in taint_res):
                    ctx = "\n".join(win_lines[max(0, k - 2):k + 1]).lower()
                    if "header" in ctx or "authorization" in wl.lower():
                        carried = "headers"
                    elif "body" in ctx:
                        carried = "body"
                    elif k == 0:
                        carried = "url"
                    else:
                        carried = "data"
                    break
            if carried:
                detail = {"carries": "secret", "via": carried}
            hit(i, net[0], net[1], _target(win_lines), **detail)

        # child processes
        if cp_imported or cp_aliases:
            called = None
            m = _CP_CALL_RE.search(line)
            if m and cp_imported:
                called = m.group(1)
            else:
                for m in _CP_METHOD_RE.finditer(line):
                    if m.group(1) in cp_aliases:
                        called = m.group(2)
                        break
            if called:
                cp_calls += 1
                hit(i, "run-shell", "child-process")
                for sv in _strings(line)[:1]:
                    if sv and " " in sv:
                        for h in analyze_line(sv, 1, 1, "js"):
                            hit(i, h.kind, h.variant, h.target, in_shell=True, **h.detail)
        if _RUNTIME_SHELL_RE.search(line):
            hit(i, "run-shell", "runtime-spawn")
        # dynamic code
        if "eval" in line and _EVAL_RE.search(line):
            hit(i, "dynamic-code", "eval")
        if "Function" in line and _NEW_FUNC_RE.search(line):
            hit(i, "dynamic-code", "new-function")
        if "vm" in line and _VM_RE.search(line):
            hit(i, "dynamic-code", "vm")
        # secrets
        for name in dict.fromkeys(_secret_env_names(line)):
            hit(i, "read-secret", "env-var", "env:" + name)
        if "process.env" in line and _ENV_ALL_RE.search(line):
            hit(i, "read-secret", "env-all")
        if "File" in line or "Stream" in line:
            if _FS_READ_RE.search(line):
                p = _path_in(line)
                v = P.classify_secret_path(p) if p else None
                if v:
                    hit(i, "read-secret", v, p[:300])
            if _FS_WRITE_RE.search(line):
                strs = [x for x in _strings(line) if x]
                if strs:
                    home = any(h in line for h in _HOME_HINTS)
                    first = strs[0]
                    p = ("~/" + first) if home and not first.startswith(("~", "/")) else first
                    pv = P.classify_persist_path(p)
                    if pv:
                        hit(i, "persist", pv, p[:300])
                    else:
                        ov = P.classify_outside_path(p)
                        if ov:
                            hit(i, "write-outside", ov, p[:300])
    if (cp_imported or cp_aliases) and cp_calls == 0:
        for i, line in enumerate(lines):
            if "child_process" in line:
                hit(i, "run-shell", "child-process-import")
                break
    return hits
