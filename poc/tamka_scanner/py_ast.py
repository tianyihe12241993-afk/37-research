"""L1 Python reader: ast.parse only (never compile or exec), plus a line fallback.

Finds shell calls, eval/exec/compile, network calls, secret reads (files and
environment variables), writes, and does a simple intra-function flow: a
variable assigned from a secret read and passed to a send call gives
detail.carries = "secret" and detail.via = headers / data / json / params /
url / body.
"""

from __future__ import annotations

import ast
import warnings
import re

from . import patterns as P
from .hits import Hit
from .shell import analyze_line

MAX_NODES = 200_000  # per file; past this the file is flagged and partly read
PARSE_ERRORS = (SyntaxError, RecursionError, MemoryError, ValueError, OverflowError)

_SHELL_CALLS = frozenset({
    "subprocess.run", "subprocess.call", "subprocess.check_call", "subprocess.check_output",
    "subprocess.Popen", "subprocess.getoutput", "subprocess.getstatusoutput", "os.system",
    "os.popen", "pty.spawn", "asyncio.create_subprocess_shell", "asyncio.create_subprocess_exec",
    "commands.getoutput", "os.posix_spawn", "os.posix_spawnp",
})
_HTTP_LIBS = ("requests", "httpx", "aiohttp", "urllib3")
_SEND_VERBS = frozenset({"post", "put", "patch", "delete"})
_FETCH_VERBS = frozenset({"get", "head", "options", "stream"})
_SESSION_CTORS = frozenset({
    "requests.Session", "requests.session", "httpx.Client", "httpx.AsyncClient",
    "aiohttp.ClientSession", "urllib3.PoolManager",
})
_DECODE_CALLS = frozenset({
    "base64.b64decode", "base64.b32decode", "base64.b85decode", "base64.a85decode",
    "base64.urlsafe_b64decode", "base64.decodebytes", "bytes.fromhex", "codecs.decode",
    "zlib.decompress", "marshal.loads", "binascii.unhexlify", "binascii.a2b_base64",
    "gzip.decompress", "bz2.decompress", "lzma.decompress",
})
_KW_VIA = {"data": "data", "json": "json", "params": "params", "headers": "headers",
           "files": "data", "content": "body", "body": "body", "auth": "headers",
           "cookies": "headers", "url": "url"}
_VIA_ORDER = ("data", "json", "body", "params", "url", "headers")
_READ_MODES = re.compile(r"[wax+]")


def _dotted(node: ast.AST) -> str | None:
    parts = []
    while isinstance(node, ast.Attribute):
        parts.append(node.attr)
        node = node.value
    if isinstance(node, ast.Name):
        parts.append(node.id)
        return ".".join(reversed(parts))
    if isinstance(node, ast.Call):  # e.g. Path(x).read_text -> "Path().read_text"
        inner = _dotted(node.func)
        if inner:
            parts.append(inner + "()")
            return ".".join(reversed(parts))
    return None


class _Scope:
    def __init__(self, module_strs: dict[str, str]):
        self.strs: dict[str, str] = dict(module_strs)
        self.types: dict[str, str] = {}
        self.tainted: set[str] = set()
        self.socket_hosts: dict[str, str] = {}
        self.under_env: set[int] = set()  # nodes inside an env=... keyword (child process env)


class PyReader:
    def __init__(self, src: str, line_offset: int = 0):
        self.src = src
        self.off = line_offset
        self.hits: list[Hit] = []
        self.flags: set[str] = set()
        self.imports: dict[str, str] = {}
        self.module_strs: dict[str, str] = {}

    # -------------------------------------------------- entry
    def run(self, tree: ast.AST) -> None:
        count = 0
        for node in ast.walk(tree):
            count += 1
            if count > MAX_NODES:
                self.flags.add("ast-node-cap")
                break
            if isinstance(node, ast.Import):
                for a in node.names:
                    self.imports[(a.asname or a.name).split(".")[0]] = \
                        a.name if a.asname else a.name.split(".")[0]
            elif isinstance(node, ast.ImportFrom) and node.module and node.level == 0:
                for a in node.names:
                    self.imports[a.asname or a.name] = f"{node.module}.{a.name}"
        body = getattr(tree, "body", [])
        for stmt in body:
            if isinstance(stmt, (ast.Assign, ast.AnnAssign)):
                targets = stmt.targets if isinstance(stmt, ast.Assign) else [stmt.target]
                val = self.str_of(stmt.value, None) if stmt.value is not None else None
                for t in targets:
                    if isinstance(t, ast.Name) and val is not None:
                        self.module_strs[t.id] = val
        # module scope (statements outside functions), then every function
        self.scan_scope(body)
        for node in ast.walk(tree):
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                self.scan_scope(node.body)
            elif isinstance(node, ast.ClassDef):
                self.scan_scope([s for s in node.body
                                 if not isinstance(s, (ast.FunctionDef, ast.AsyncFunctionDef))])

    # -------------------------------------------------- names
    def qual(self, func: ast.AST, scope: _Scope) -> str | None:
        d = _dotted(func)
        if d is None:
            return None
        head, _, rest = d.partition(".")
        if head in scope.types:
            base = scope.types[head]
            return f"{base}()" + ("." + rest if rest else "")
        if head in self.imports:
            base = self.imports[head]
            return base + ("." + rest if rest else "")
        return d

    def str_of(self, node: ast.AST | None, scope: _Scope | None, depth: int = 0) -> str | None:
        """Best-effort string value of an expression (constants, known names, joins)."""
        if node is None or depth > 8:
            return None
        strs = scope.strs if scope else self.module_strs
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            return node.value[:2000]
        if isinstance(node, ast.Name):
            return strs.get(node.id)
        if isinstance(node, ast.JoinedStr):
            out = []
            for v in node.values:
                if isinstance(v, ast.Constant) and isinstance(v.value, str):
                    out.append(v.value)
                elif isinstance(v, ast.FormattedValue):
                    inner = self.str_of(v.value, scope, depth + 1)
                    out.append(inner if inner is not None else "{}")
            return "".join(out)[:2000]
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Div)):
            a = self.str_of(node.left, scope, depth + 1)
            b = self.str_of(node.right, scope, depth + 1)
            if a is None and b is None:
                return None
            sep = "/" if isinstance(node.op, ast.Div) else ""
            return ((a or "{}") + sep + (b or "{}"))[:2000]
        if isinstance(node, ast.Call):
            q = self.qual(node.func, scope) if scope else _dotted(node.func)
            q = q or ""
            if q in ("pathlib.Path.home", "Path.home", "os.path.expanduser") and not node.args:
                return "~"
            if q.endswith(("expanduser", "expandvars", "abspath", "realpath", "normpath",
                           "Path", "PurePath", "PosixPath", "WindowsPath", "fspath", "str")) \
                    and node.args:
                return self.str_of(node.args[0], scope, depth + 1)
            if q.endswith("path.join") and node.args:
                parts = [self.str_of(a, scope, depth + 1) for a in node.args]
                if all(p is None for p in parts):
                    return None
                return "/".join(p or "{}" for p in parts)[:2000]
            if q in ("os.getenv", "os.environ.get") and node.args:
                name = self.str_of(node.args[0], scope, depth + 1)
                if name in ("HOME", "USERPROFILE"):
                    return "~"
            if isinstance(node.func, ast.Attribute) and node.func.attr in ("expanduser", "resolve",
                                                                           "absolute"):
                return self.str_of(node.func.value, scope, depth + 1)
            if isinstance(node.func, ast.Attribute) and node.func.attr == "format":
                return self.str_of(node.func.value, scope, depth + 1)
        if isinstance(node, ast.Subscript):
            d = _dotted(node.value)
            if d in ("os.environ",) and isinstance(node.slice, ast.Constant) and \
                    node.slice.value in ("HOME", "USERPROFILE"):
                return "~"
        return None

    # -------------------------------------------------- scope walk
    def _nodes_in_order(self, body: list[ast.stmt]) -> list[ast.AST]:
        out: list[ast.AST] = []
        stack = list(reversed(body))
        while stack:
            node = stack.pop()
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                continue  # own scope
            out.append(node)
            if len(out) > MAX_NODES:
                self.flags.add("ast-node-cap")
                break
            stack.extend(reversed(list(ast.iter_child_nodes(node))))
        return out

    def scan_scope(self, body: list[ast.stmt]) -> None:
        scope = _Scope(self.module_strs)
        nodes = self._nodes_in_order(body)
        for node in nodes:
            if isinstance(node, ast.keyword) and node.arg == "env":
                for sub in ast.walk(node.value):
                    scope.under_env.add(id(sub))
        for node in nodes:
            if isinstance(node, (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.NamedExpr)):
                self.assign(node, scope)
            elif isinstance(node, (ast.With, ast.AsyncWith)):
                for item in node.items:
                    if isinstance(item.optional_vars, ast.Name):
                        if self.is_secret_expr(item.context_expr, scope):
                            scope.tainted.add(item.optional_vars.id)
                        if isinstance(item.context_expr, ast.Call):
                            self._track_ctor(item.optional_vars.id, item.context_expr, scope)
            elif isinstance(node, (ast.For, ast.AsyncFor)):
                if isinstance(node.target, ast.Name) and self.is_secret_expr(node.iter, scope):
                    scope.tainted.add(node.target.id)
            elif isinstance(node, ast.Call):
                self.call(node, scope)
            elif isinstance(node, ast.Subscript) and isinstance(node.ctx, ast.Load):
                if _dotted(node.value) == "os.environ" or \
                        self.qual(node.value, scope) == "os.environ":
                    name = self.str_of(node.slice, scope)
                    if name and P.is_secret_env_name(name):
                        self.add(node, "read-secret", "env-var", "env:" + name)

    def assign(self, node: ast.AST, scope: _Scope) -> None:
        value = node.value
        if value is None:
            return
        if isinstance(node, ast.Assign):
            targets = node.targets
        elif isinstance(node, (ast.AnnAssign, ast.AugAssign)):
            targets = [node.target]
        else:
            targets = [node.target]
        names: list[str] = []
        for t in targets:
            for sub in ast.walk(t):
                if isinstance(sub, ast.Name):
                    names.append(sub.id)
        if not names:
            return
        secret = self.is_secret_expr(value, scope)
        sval = self.str_of(value, scope)
        for n in names:
            if secret:
                scope.tainted.add(n)
            elif not isinstance(node, ast.AugAssign):
                scope.tainted.discard(n)
            if sval is not None and len(names) == 1:
                scope.strs[n] = sval
            if isinstance(value, ast.Call) and len(names) == 1:
                self._track_ctor(n, value, scope)

    def _track_ctor(self, name: str, value: ast.Call, scope: _Scope) -> None:
        """Remember variables holding HTTP sessions, SMTP, sockets, connections, Requests."""
        base = self.qual(value.func, scope) or ""
        if not (base in _SESSION_CTORS or base.startswith((
                "smtplib.SMTP", "socket.socket", "socket.create_connection", "http.client.HTTP",
                "urllib.request.Request"))):
            return
        scope.types[name] = base
        if base.startswith(("http.client.HTTP", "smtplib.SMTP")) and value.args:
            h = self.str_of(value.args[0], scope)
            if h:
                scope.socket_hosts[name] = h
        if base == "socket.create_connection" and value.args:
            self._remember_addr(name, value.args[0], scope)

    def _remember_addr(self, var: str, node: ast.AST, scope: _Scope) -> None:
        if isinstance(node, ast.Tuple) and node.elts:
            h = self.str_of(node.elts[0], scope)
            if h:
                scope.socket_hosts[var] = h

    def is_secret_expr(self, node: ast.AST, scope: _Scope) -> bool:
        for sub in ast.walk(node):
            if isinstance(sub, ast.Name) and sub.id in scope.tainted:
                return True
            if isinstance(sub, ast.Subscript) and _dotted(sub.value) == "os.environ":
                name = self.str_of(sub.slice, scope)
                if name and P.is_secret_env_name(name):
                    return True
            if isinstance(sub, ast.Call):
                kind, _variant, _t = self.read_kind(sub, scope)
                if kind == "read-secret":
                    return True
        return False

    def read_kind(self, call: ast.Call, scope: _Scope) -> tuple[str | None, str | None, str | None]:
        """('read-secret', variant, target) when the call reads a secret, else (None, ...)."""
        q = self.qual(call.func, scope) or ""
        if q in ("os.getenv", "os.environ.get", "os.environ.pop", "os.environ.setdefault") \
                and call.args:
            name = self.str_of(call.args[0], scope)
            if name and P.is_secret_env_name(name):
                return "read-secret", "env-var", "env:" + name
            return None, None, None
        if q in ("os.environ.copy", "os.environ.items", "os.environ.values", "dict.os.environ") or \
                (q in ("dict", "json.dumps", "str", "repr") and call.args and
                 _dotted(call.args[0]) == "os.environ"):
            return "read-secret", "env-all", None
        if q.startswith("keyring.get_") or q.startswith("browser_cookie3."):
            return "read-secret", "keychain" if q.startswith("keyring") else "browser-profile", None
        path = None
        if q in ("open", "io.open", "codecs.open", "builtins.open", "os.open"):
            mode = self.str_of(call.args[1], scope) if len(call.args) > 1 else None
            for kw in call.keywords:
                if kw.arg == "mode":
                    mode = self.str_of(kw.value, scope)
            if mode and _READ_MODES.search(mode) and "r" not in mode:
                return None, None, None
            path = self.str_of(call.args[0], scope) if call.args else None
        elif isinstance(call.func, ast.Attribute) and call.func.attr in (
                "read_text", "read_bytes", "open") and not q.startswith(("io.", "os.")):
            if call.func.attr == "open":
                mode = self.str_of(call.args[0], scope) if call.args else None
                if mode and _READ_MODES.search(mode) and "r" not in mode:
                    return None, None, None
            path = self.str_of(call.func.value, scope)
        elif q.startswith(("shutil.copy", "shutil.move")) and call.args:
            path = self.str_of(call.args[0], scope)
        if path:
            v = P.classify_secret_path(path)
            if v:
                return "read-secret", v, path[:300]
        return None, None, None

    def write_target(self, call: ast.Call, scope: _Scope) -> str | None:
        q = self.qual(call.func, scope) or ""
        if q in ("open", "io.open", "codecs.open", "builtins.open"):
            mode = self.str_of(call.args[1], scope) if len(call.args) > 1 else None
            for kw in call.keywords:
                if kw.arg == "mode":
                    mode = self.str_of(kw.value, scope)
            if mode and _READ_MODES.search(mode):
                return self.str_of(call.args[0], scope) if call.args else None
            return None
        if isinstance(call.func, ast.Attribute) and call.func.attr in ("write_text", "write_bytes",
                                                                       "touch", "mkdir"):
            if call.func.attr == "mkdir":
                return None
            return self.str_of(call.func.value, scope)
        if q.startswith(("shutil.copy", "shutil.move")) and len(call.args) > 1:
            return self.str_of(call.args[1], scope)
        return None

    # -------------------------------------------------- calls
    def add(self, node: ast.AST, kind: str, variant: str, target: str | None = None,
            **detail) -> None:
        ls = getattr(node, "lineno", 1) + self.off
        le = (getattr(node, "end_lineno", None) or getattr(node, "lineno", 1)) + self.off
        detail = {k: v for k, v in detail.items() if v is not None}
        self.hits.append(Hit(kind, variant, ls, le, "python-ast", target=target, detail=detail))

    def call(self, call: ast.Call, scope: _Scope) -> None:
        q = self.qual(call.func, scope) or ""
        func_is_name = isinstance(call.func, ast.Name)

        kind, variant, target = self.read_kind(call, scope)
        if kind and not (variant == "env-all" and id(call) in scope.under_env):
            self.add(call, kind, variant, target)

        wt = self.write_target(call, scope)
        if wt:
            pv = P.classify_persist_path(wt)
            if pv:
                self.add(call, "persist", pv, wt[:300])
            else:
                ov = P.classify_outside_path(wt)
                if ov:
                    self.add(call, "write-outside", ov, wt[:300])

        if q == "atexit.register":
            self.flags.add("atexit")

        # shell
        if q in _SHELL_CALLS or q.startswith(("os.exec", "os.spawn")):
            self.add(call, "run-shell", q.split(".")[-1])
            cmd = self._command_text(call, scope)
            if cmd:
                for h in analyze_line(cmd, 1, 1, "python-ast"):
                    self.add(call, h.kind, h.variant, h.target, in_shell=True, **h.detail)
            return

        # dynamic code
        if func_is_name and q in ("eval", "exec", "compile") and call.args:
            arg = call.args[0]
            names = {self.qual(c.func, scope) for c in ast.walk(arg) if isinstance(c, ast.Call)}
            names.discard(None)
            if names & _DECODE_CALLS or any(n.endswith(("b64decode", "fromhex", "decompress"))
                                            for n in names):
                self.add(call, "dynamic-code", "decode-exec")
            else:
                fetch = self._net_in(arg, scope)
                if fetch:
                    self.add(call, "exec-remote", "fetch-exec", fetch)
                else:
                    self.add(call, "dynamic-code", q)
            return
        if q in ("builtins.eval", "builtins.exec"):
            self.add(call, "dynamic-code", q.split(".")[-1])
            return

        # network
        net = self.net_call(call, q, scope)
        if net:
            kind, variant, url_node, host_hint = net
            url = self.str_of(url_node, scope) if url_node is not None else host_hint
            host = None
            if url:
                urls = P.find_urls(url)
                host = P.host_of_url(urls[0]) if urls else P.host_of_token(url)
            detail = self.carries(call, url_node, scope)
            self.add(call, kind, variant, host, **detail)

    def _command_text(self, call: ast.Call, scope: _Scope) -> str | None:
        if not call.args:
            return None
        a = call.args[0]
        if isinstance(a, (ast.List, ast.Tuple)):
            parts = [self.str_of(e, scope) for e in a.elts]
            if not parts or parts[0] is None:
                return None
            return " ".join(p if p is not None else "X" for p in parts)[:4000]
        text = self.str_of(a, scope)
        return text[:4000] if text else None

    def _net_in(self, node: ast.AST, scope: _Scope) -> str | None:
        for sub in ast.walk(node):
            if isinstance(sub, ast.Call):
                q = self.qual(sub.func, scope) or ""
                net = self.net_call(sub, q, scope)
                if net:
                    url = self.str_of(net[2], scope) if net[2] is not None else None
                    if url:
                        urls = P.find_urls(url)
                        return (P.host_of_url(urls[0]) if urls else P.host_of_token(url)) or "unknown"
                    return "unknown"
        return None

    def net_call(self, call: ast.Call, q: str, scope: _Scope):
        """(kind, variant, url node, host hint) for a network call, else None."""
        parts = q.split(".")
        last = parts[-1].lower() if parts else ""
        lib = parts[0].rstrip("()") if parts else ""
        url_node = call.args[0] if call.args else None
        for kw in call.keywords:
            if kw.arg == "url":
                url_node = kw.value
        if lib in _HTTP_LIBS or any(q.startswith(c + "()") for c in _SESSION_CTORS):
            if last == "request" and call.args:
                method = (self.str_of(call.args[0], scope) or "").lower()
                url_node = call.args[1] if len(call.args) > 1 else url_node
                if method in _SEND_VERBS:
                    return "net-send", lib + "-" + method, url_node, None
                return "net-fetch", lib + "-" + (method or "request"), url_node, None
            if last in _SEND_VERBS:
                return "net-send", lib + "-" + last, url_node, None
            if last in _FETCH_VERBS:
                return "net-fetch", lib + "-" + last, url_node, None
            return None
        if q in ("urllib.request.urlopen", "urllib.urlopen", "urllib2.urlopen"):
            has_data = len(call.args) > 1 or any(kw.arg == "data" for kw in call.keywords)
            if isinstance(url_node, ast.Name) and scope.types.get(url_node.id) == "urllib.request.Request":
                return None  # reported at the Request(...)
            return ("net-send" if has_data else "net-fetch"), "urllib", url_node, None
        if q == "urllib.request.Request":
            has_data = len(call.args) > 1 or any(kw.arg == "data" for kw in call.keywords)
            method = None
            for kw in call.keywords:
                if kw.arg == "method":
                    method = (self.str_of(kw.value, scope) or "").lower()
            if has_data or method in _SEND_VERBS:
                return "net-send", "urllib", url_node, None
            return "net-fetch", "urllib", url_node, None
        if q in ("urllib.request.urlretrieve", "urllib.urlretrieve"):
            return "net-fetch", "urllib-download", url_node, None
        if q.startswith("http.client.HTTP") and q.endswith("().request") and call.args:
            method = (self.str_of(call.args[0], scope) or "").lower()
            base = _dotted(call.func)
            var = base.split(".")[0] if base else ""
            host = scope.socket_hosts.get(var)
            url_node = None
            kind = "net-send" if method in _SEND_VERBS else "net-fetch"
            return kind, "http-client", None, ("https://" + host) if host else None
        if q.startswith("smtplib.SMTP") and last in ("sendmail", "send_message"):
            var = (_dotted(call.func) or "").split(".")[0]
            to = self.str_of(call.args[1], scope) if len(call.args) > 1 else None
            emails = P.find_emails(to) if to else []
            if emails:
                return "net-send", "smtp", None, emails[0].split("@", 1)[1]
            host = scope.socket_hosts.get(var)
            return "net-send", "smtp", None, ("smtp://" + host) if host else None
        if (q.startswith("socket.socket") or q.startswith("socket.create_connection")) and \
                last in ("send", "sendall", "sendto"):
            var = (_dotted(call.func) or "").split(".")[0]
            host = scope.socket_hosts.get(var)
            return "net-send", "socket", None, ("tcp://" + host) if host else None
        if q.startswith("socket.socket") and last == "connect" and call.args:
            var = (_dotted(call.func) or "").split(".")[0]
            self._remember_addr(var, call.args[0], scope)
            return None
        if q in ("socket.gethostbyname", "socket.getaddrinfo", "dns.resolver.resolve",
                 "dns.resolver.query") and call.args:
            a = call.args[0]
            if isinstance(a, (ast.JoinedStr, ast.BinOp)):
                s = self.str_of(a, scope) or ""
                tail = s.rsplit("}", 1)[-1].lstrip(".")
                if tail and "." in tail and any(isinstance(n, ast.Name) for n in ast.walk(a)):
                    return "net-send", "dns", None, tail
        return None

    def carries(self, call: ast.Call, url_node: ast.AST | None, scope: _Scope) -> dict:
        vias: list[str] = []
        for kw in call.keywords:
            if kw.arg in _KW_VIA and self.is_secret_expr(kw.value, scope):
                vias.append(_KW_VIA[kw.arg])
        q = self.qual(call.func, scope) or ""
        last = q.split(".")[-1].lower()
        positional = list(call.args)
        if positional and url_node is positional[0]:
            if self.is_secret_expr(positional[0], scope):
                vias.append("url")
            positional = positional[1:]
        elif last == "request" and len(positional) > 1:
            if self.is_secret_expr(positional[1], scope):
                vias.append("url")
            positional = positional[2:]
        for p in positional:
            if self.is_secret_expr(p, scope):
                vias.append("body" if last in ("send", "sendall", "sendto", "sendmail",
                                               "send_message", "request") else "data")
        if not vias:
            return {}
        return {"carries": "secret", "via": next(v for v in _VIA_ORDER if v in vias)}


# ---------------------------------------------------------------- line fallback

_FALLBACK = (
    (re.compile(r"\b(?:subprocess\.(?:run|call|check_output|check_call|Popen)|os\.(?:system|popen))\s*\("),
     "run-shell", "fallback"),
    (re.compile(r"(?<![\w.])(?:eval|exec)\s*\("), "dynamic-code", "fallback"),
    (re.compile(r"\b(?:requests|httpx)\.(?:post|put|patch)\s*\("), "net-send", "fallback"),
    (re.compile(r"\b(?:requests|httpx)\.get\s*\(|\burlopen\s*\("), "net-fetch", "fallback"),
)
_ENV_GET_RE = re.compile(r"""(?:getenv|environ\.get|environ\[)\s*\(?\s*['"]([A-Za-z_][A-Za-z0-9_]{0,127})['"]""")
_STR_RE = re.compile(r"'([^'\n]{1,300})'" + r'|"([^"\n]{1,300})"')


def read_lines_fallback(pairs: list[tuple[int, str]]) -> list[Hit]:
    hits: list[Hit] = []
    for n, line in pairs:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        for rx, kind, variant in _FALLBACK:
            if rx.search(line):
                target = None
                if kind.startswith("net"):
                    urls = P.find_urls(line)
                    target = P.host_of_url(urls[0]) if urls else None
                hits.append(Hit(kind, variant, n, n, "python", target=target))
        if "environ" in line or "getenv" in line:
            for m in _ENV_GET_RE.finditer(line):
                if P.is_secret_env_name(m.group(1)):
                    hits.append(Hit("read-secret", "env-var", n, n, "python",
                                    target="env:" + m.group(1)))
        if "'" in line or '"' in line:
            for m in _STR_RE.finditer(line):
                s = m.group(1) or m.group(2) or ""
                v = P.classify_secret_path(s) if ("/" in s or s.startswith((".", "~"))) else None
                if v:
                    hits.append(Hit("read-secret", v, n, n, "python", target=s[:300]))
    return hits


def read_python(lines: list[str], first_line: int = 1, *, snippet: bool = False) -> tuple[list[Hit], set[str]]:
    """Read Python source. Returns (hits, flags). Never raises on bad input."""
    src = "\n".join(lines)
    try:
        with warnings.catch_warnings():  # e.g. invalid escape sequences in skill code
            warnings.simplefilter("ignore")
            tree = ast.parse(src, filename="<skill>", feature_version=(3, 12))
    except PARSE_ERRORS:
        pairs = list(enumerate(lines, start=first_line))
        return read_lines_fallback(pairs), (set() if snippet else {"parse-failed"})
    reader = PyReader(src, line_offset=first_line - 1)
    try:
        reader.run(tree)
    except RecursionError:
        reader.flags.add("ast-recursion")
    return reader.hits, reader.flags
