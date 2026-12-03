"""L1 shell / PowerShell reader: line based, no execution.

Input is (line number, text) pairs: a whole script, a fenced block's body, an
inline code span or a command string found in Python/JS. Backslash and
backtick continuations are joined. Each logical line is split (quote aware,
one linear pass) into pipelines of commands and $( ) / <( ) substitutions,
then matched against command words. No regex here spans two tokens.
"""

from __future__ import annotations

import posixpath
import re
import shlex

from . import patterns as P
from .hits import Hit

MAX_LOGICAL_CHARS = 20_000
MAX_TOKENS = 200
MAX_SUBST_DEPTH = 2
MAX_SUBSTS = 8  # substitutions analysed per logical line
MAX_COMMANDS = 48  # commands analysed per logical line (time guard)

DOWNLOADERS = frozenset({"curl", "wget", "iwr", "irm", "invoke-webrequest", "invoke-restmethod",
                         "aria2c", "fetch"})
RUNNERS = frozenset({"sh", "bash", "zsh", "dash", "ksh", "fish", "python", "python3", "node",
                     "perl", "ruby", "php", "iex", "invoke-expression", "pwsh", "powershell",
                     "source", ".", "deno", "bun", "sudo"})
_PREFIX_WORDS = frozenset({"sudo", "doas", "env", "time", "nohup", "exec", "command", "nice",
                           "builtin", "noglob", "&"})
_DECODERS = ("base64", "openssl", "xxd", "certutil")
_NPX_LIKE = {"npx": "npx", "bunx": "npx", "uvx": "uvx"}

_ENV_REF_RE = re.compile(r"\$\{?([A-Za-z_][A-Za-z0-9_]{0,127})")
_PS_ENV_RE = re.compile(r"(?i)\$env:([A-Za-z_][A-Za-z0-9_]{0,127})")
_CMD_ENV_RE = re.compile(r"%([A-Za-z_][A-Za-z0-9_]{0,127})%")
_IEX_RE = re.compile(r"(?i)(?<![\w-])(?:iex|invoke-expression)(?![\w-])")
_PS_DL_WORDS = ("iwr", "irm", "invoke-webrequest", "invoke-restmethod", "downloadstring",
                "net.webclient", "downloadfile", "curl", "wget", "start-bitstransfer")
_ASSIGN_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_]{0,127}=")

# package manager word -> (install sub-commands or None when the word itself installs)
_INSTALLERS = {
    "pip": {"install"}, "pip3": {"install"}, "pipx": {"install"}, "uv": {"add", "pip"},
    "poetry": {"add"}, "conda": {"install"}, "mamba": {"install"}, "micromamba": {"install"},
    "npm": {"install", "i", "add", "ci"}, "yarn": {"add", "install", "global"},
    "pnpm": {"add", "install", "i"}, "bun": {"add", "install", "i"},
    "brew": {"install", "reinstall"}, "apt": {"install"}, "apt-get": {"install"},
    "yum": {"install"}, "dnf": {"install"}, "zypper": {"install", "in"}, "apk": {"add"},
    "pacman": {"-s", "-sy", "-syu"}, "cargo": {"install", "add"}, "go": {"install", "get"},
    "gem": {"install"}, "choco": {"install"}, "winget": {"install"}, "scoop": {"install"},
    "composer": {"require", "install"}, "dotnet": {"add"}, "install-module": None,
    "install-package": None, "port": {"install"}, "nix-env": {"-i", "-ia"},
}
_INDEX_FLAGS = frozenset({"--index-url", "-i", "--extra-index-url", "--registry", "--find-links",
                          "-f", "--source", "--repository"})


# ---------------------------------------------------------------- splitting

def logical_lines(pairs: list[tuple[int, str]]) -> list[tuple[int, int, str]]:
    """Join continuation lines; returns (first line, last line, text)."""
    out: list[tuple[int, int, str]] = []
    buf: list[str] = []
    start = None
    last = None
    for n, text in pairs:
        if start is None:
            start = n
        last = n
        stripped = text.rstrip()
        if stripped.endswith("\\") and not stripped.endswith("\\\\"):
            buf.append(stripped[:-1])
            if sum(len(b) for b in buf) < MAX_LOGICAL_CHARS:
                continue
        elif stripped.endswith(" `"):
            buf.append(stripped[:-1])
            if sum(len(b) for b in buf) < MAX_LOGICAL_CHARS:
                continue
        else:
            buf.append(text)
        out.append((start, last, " ".join(buf)[:MAX_LOGICAL_CHARS]))
        buf, start = [], None
    if buf and start is not None:
        out.append((start, last, " ".join(buf)[:MAX_LOGICAL_CHARS]))
    return out


def split_line(text: str) -> tuple[list[list[str]], list[tuple[str, str]]]:
    """Split a logical line into pipelines of command strings, plus substitutions.

    Returns (pipelines, substitutions) where each substitution is (kind, inner
    text) with kind "$(" / "<(" / ">(" / "`". One pass; quotes respected;
    comments (# at a word start outside quotes) end the line.
    """
    pipelines: list[list[str]] = [[]]
    substs: list[tuple[str, str]] = []
    cur: list[str] = []
    quote = ""
    stack: list[tuple[str, int]] = []  # open substitutions: (kind, start index in text)
    i, n = 0, len(text)

    def end_command():
        cmd = "".join(cur).strip()
        cur.clear()
        if cmd:
            pipelines[-1].append(cmd)

    while i < n:
        c = text[i]
        if quote == "'":
            cur.append(c)
            if c == "'":
                quote = ""
            i += 1
            continue
        if c == "\\" and i + 1 < n:
            cur.append(text[i:i + 2])
            i += 2
            continue
        if quote == '"':
            if c == '"':
                quote = ""
            elif c == "$" and i + 1 < n and text[i + 1] == "(":
                stack.append(("$(", i + 2))
            elif c == ")" and stack:
                kind, s = stack.pop()
                substs.append((kind, text[s:i]))
            cur.append(c)
            i += 1
            continue
        if c in "'\"":
            quote = c
            cur.append(c)
            i += 1
            continue
        if c == "#" and (i == 0 or text[i - 1] in " \t;|&(") and not stack:
            break
        if c in "$<>" and i + 1 < n and text[i + 1] == "(":
            stack.append((c + "(", i + 2))
            cur.append(text[i:i + 2])
            i += 2
            continue
        if c == "(" and stack:
            stack.append(("(", i + 1))
            cur.append(c)
            i += 1
            continue
        if c == ")" and stack:
            kind, s = stack.pop()
            if kind != "(":
                substs.append((kind, text[s:i]))
            cur.append(c)
            i += 1
            continue
        if c == "`" and not stack:
            j = text.find("`", i + 1)
            if j != -1:
                substs.append(("`", text[i + 1:j]))
                cur.append(text[i:j + 1])
                i = j + 1
                continue
        if not stack:
            two = text[i:i + 2]
            if two in ("&&", "||"):
                end_command()
                pipelines.append([])
                i += 2
                continue
            if c == "|":
                end_command()
                i += 1
                continue
            if c in ";\n" or (c == "&" and two != "&>" and (i == 0 or text[i - 1] != ">")):
                end_command()
                pipelines.append([])
                i += 1
                continue
        cur.append(c)
        i += 1
    end_command()
    # unclosed substitutions: keep only the outermost one (the rest is inside it)
    for kind, s in stack:
        if kind != "(":
            substs.append((kind, text[s:]))
            break
    # outer substitutions first; inner ones are found again when the outer is analysed
    substs.sort(key=lambda ks: -len(ks[1]))
    out, count = [], 0
    for p in pipelines:
        if p and count < MAX_COMMANDS:
            out.append(p[:MAX_COMMANDS - count])
            count += len(out[-1])
    return out, substs[:MAX_SUBSTS]


def tokens_of(cmd: str) -> list[str]:
    try:
        toks = shlex.split(cmd, posix=True)
    except ValueError:
        toks = cmd.split()
    return toks[:MAX_TOKENS]


def command_word(toks: list[str]) -> tuple[str, int]:
    """(lower-cased command word, its index), skipping sudo/env/VAR=x prefixes."""
    i = 0
    while i < len(toks):
        t = toks[i]
        low = t.lower()
        if _ASSIGN_RE.match(t) and i < len(toks) - 1:
            i += 1
            continue
        if low in _PREFIX_WORDS:
            if i == len(toks) - 1:
                return low, i  # `env` or `time` alone is the command
            i += 1
            while i < len(toks) and toks[i].startswith("-"):
                i += 1
                if low in ("sudo", "doas") and toks[i - 1] in ("-u", "-g") and i < len(toks):
                    i += 1
            continue
        word = posixpath.basename(low.replace("\\", "/"))
        if word.endswith(".exe"):
            word = word[:-4]
        return word, i
    return "", len(toks)


# ---------------------------------------------------------------- helpers

def _first_host(args: list[str], skip_values_of: frozenset[str] = frozenset()) -> tuple[str | None, str | None]:
    """(host, url) of the first URL-like argument."""
    skip = False
    for a in args:
        if skip:
            skip = False
            continue
        if a in skip_values_of:
            skip = True
            continue
        if a.startswith("-") and "://" not in a:
            continue
        for u in P.find_urls(a):
            h = P.host_of_url(u)
            if h:
                return h, u
        h = P.host_of_token(a)
        if h:
            return h, a
    return None, None


def secret_env_refs(text: str) -> list[str]:
    if "$" not in text and "%" not in text:
        return []
    names = [m.group(1) for m in _ENV_REF_RE.finditer(text)]
    names += [m.group(1) for m in _PS_ENV_RE.finditer(text)]
    if "%" in text:
        names += [m.group(1) for m in _CMD_ENV_RE.finditer(text)]
    return [n for n in names if P.is_secret_env_name(n)]


def _carries_secret(value: str) -> bool:
    if secret_env_refs(value):
        return True
    for tok in value.replace("@", " ").replace("<", " ").split():
        if P.classify_secret_path(tok):
            return True
    return False


_CURL_VALUE_FLAGS = {
    "-d": "data", "--data": "data", "--data-raw": "data", "--data-binary": "data",
    "--data-urlencode": "data", "--data-ascii": "data", "--json": "json",
    "-F": "data", "--form": "data", "--form-string": "data",
    "-T": "body", "--upload-file": "body", "-H": "headers", "--header": "headers",
    "-X": "method", "--request": "method", "-o": "output", "--output": "output",
    "-u": "headers", "--user": "headers", "-b": "headers", "--cookie": "headers",
    "-A": "", "--user-agent": "", "-e": "", "--referer": "", "-w": "", "--write-out": "",
    "--connect-timeout": "", "-m": "", "--max-time": "", "--retry": "", "-x": "", "--proxy": "",
    "--url": "url",
}
_WGET_VALUE_FLAGS = {
    "--post-data": "data", "--post-file": "data", "--body-data": "data", "--body-file": "data",
    "--header": "headers", "--method": "method", "-O": "output", "--output-document": "output",
    "-P": "", "--directory-prefix": "", "-U": "", "--user-agent": "", "-T": "", "--timeout": "",
}
_PS_VALUE_FLAGS = {
    "-method": "method", "-body": "data", "-infile": "body", "-headers": "headers",
    "-outfile": "output", "-uri": "url", "-contenttype": "", "-useragent": "",
}
_VIA_ORDER = ("data", "json", "body", "url", "headers")
_SEND_METHODS = ("POST", "PUT", "PATCH", "DELETE")


def _parse_http_tool(word: str, args: list[str]) -> dict:
    """Flags of a curl / wget / iwr command: values by role, URL, output."""
    table = _CURL_VALUE_FLAGS if word in ("curl", "aria2c", "fetch") else (
        _WGET_VALUE_FLAGS if word == "wget" else _PS_VALUE_FLAGS)
    roles: dict[str, list[str]] = {}
    positional: list[str] = []
    remote_name = False
    i = 0
    while i < len(args):
        a = args[i]
        key = a.lower() if table is _PS_VALUE_FLAGS else a
        if "=" in a and a.startswith("--"):
            k, v = a.split("=", 1)
            if k in table:
                roles.setdefault(table[k], []).append(v)
                i += 1
                continue
        if key in table:
            if i + 1 < len(args):
                roles.setdefault(table[key], []).append(args[i + 1])
            i += 2
            continue
        if table is _CURL_VALUE_FLAGS and len(a) > 2 and a[0] == "-" and a[1] != "-" and \
                a[:2] in table:
            roles.setdefault(table[a[:2]], []).append(a[2:])
            i += 1
            continue
        if a in ("-O", "--remote-name") and table is _CURL_VALUE_FLAGS:
            remote_name = True
        if not a.startswith("-"):
            positional.append(a)
        i += 1
    host, url = _first_host(positional + roles.get("url", []))
    return {"roles": roles, "host": host, "url": url, "remote_name": remote_name,
            "positional": positional}


def _write_targets(word: str, toks: list[str], start: int) -> list[str]:
    """Files a command writes: redirections, tee, cp/mv/install/ln dest, PowerShell writers."""
    out: list[str] = []
    args = toks[start + 1:]
    for k, t in enumerate(toks):
        if t in (">", ">>", "1>", "1>>", "&>", "&>>", "2>", "2>>") and k + 1 < len(toks):
            out.append(toks[k + 1])
        elif t.startswith((">", "1>")) and len(t.lstrip("1>&")) > 0 and not t.startswith(">("):
            out.append(t.lstrip("1>&"))
        elif ">>" in t and not t.startswith(">") and "://" not in t:
            out.append(t.split(">>", 1)[1])
    files = [a for a in args if not a.startswith("-")]
    if word == "tee":
        out += files
    elif word in ("cp", "mv", "install", "ln", "rsync", "copy", "move", "copy-item",
                  "move-item") and len(files) >= 2:
        out.append(files[-1])
    elif word in ("out-file", "set-content", "add-content", "new-item"):
        low = [a.lower() for a in args]
        for flag in ("-filepath", "-path", "-literalpath"):
            if flag in low and low.index(flag) + 1 < len(args):
                out.append(args[low.index(flag) + 1])
                break
        else:
            if files:
                out.append(files[0])
    elif word == "sed" and any(a.startswith("-i") for a in args) and files:
        out.append(files[-1])
    elif word == "dd":
        out += [a[3:] for a in args if a.startswith("of=")]
    return [o for o in out if o and o not in ("/dev/null", "-")]


# ---------------------------------------------------------------- analysis

class _State:
    """Per-input state: files downloaded and made executable, for download-then-run."""

    def __init__(self) -> None:
        self.downloaded: dict[str, tuple[str | None, int]] = {}
        self.chmodded: set[str] = set()


def read_shell(pairs: list[tuple[int, str]], via: str = "shell") -> list[Hit]:
    state = _State()
    hits: list[Hit] = []
    for ls, le, text in logical_lines(pairs):
        if not text.strip():
            continue
        hits += analyze_line(text, ls, le, via, state)
    return hits


def analyze_line(text: str, ls: int, le: int, via: str, state: _State | None = None,
                 depth: int = 0) -> list[Hit]:
    state = state or _State()
    hits: list[Hit] = []
    pipelines, substs = split_line(text)
    low = text.lower()

    def hit(kind, variant, target=None, line_start=ls, **detail):
        detail = {k: v for k, v in detail.items() if v is not None}
        hits.append(Hit(kind, variant, line_start, le, via, target=target, detail=detail))

    # PowerShell: iex (iwr ...), iex ((New-Object Net.WebClient).DownloadString(...))
    if "iex" in low or "invoke-expression" in low:
        if _IEX_RE.search(text):
            if any(w in low for w in _PS_DL_WORDS):
                host, _ = _first_host(text.replace("'", " ").replace('"', " ").replace("(", " ")
                                      .replace(")", " ").split())
                hit("exec-remote", "ps-iex-download", host)
            else:
                hit("dynamic-code", "ps-iex")

    # substitutions: bash <(curl ...), sh -c "$(curl ...)", eval "$(curl ...)"
    for kind, inner in substs:
        itoks = tokens_of(inner)
        iword, iidx = command_word(itoks)
        if iword in DOWNLOADERS:
            outer_words = set()
            for pipe in pipelines:
                for cmd in pipe:
                    if inner in cmd:
                        ow, _ = command_word(tokens_of(cmd))
                        outer_words.add(ow)
                        if " -c " in f" {cmd} ":
                            outer_words.add("sh")
            if outer_words & (RUNNERS | {"eval"}):
                info = _parse_http_tool(iword, itoks[iidx + 1:])
                hit("exec-remote", "subst-run", info["host"])
        if depth < MAX_SUBST_DEPTH:
            hits += analyze_line(inner, ls, le, via, state, depth + 1)

    for pipe in pipelines:
        hits += _analyze_pipeline(pipe, ls, le, via, state)
    return hits


def _analyze_pipeline(pipe: list[str], ls: int, le: int, via: str, state: _State) -> list[Hit]:
    hits: list[Hit] = []
    parsed = []
    for cmd in pipe:
        toks = tokens_of(cmd)
        word, idx = command_word(toks)
        parsed.append((cmd, toks, word, idx))

    def hit(kind, variant, target=None, line_start=ls, **detail):
        detail = {k: v for k, v in detail.items() if v is not None}
        hits.append(Hit(kind, variant, line_start, le, via, target=target, detail=detail))

    dl_index = next((k for k, p in enumerate(parsed) if p[2] in DOWNLOADERS), None)
    piped_to_runner = False
    if dl_index is not None:
        for k in range(dl_index + 1, len(parsed)):
            w = parsed[k][2]
            if w in RUNNERS:
                if w == "sudo":
                    continue
                piped_to_runner = True
                break
    reads_secret_upstream = False
    for k, (cmd, toks, word, idx) in enumerate(parsed):
        args = toks[idx + 1:]
        # decode pipes
        if word in _DECODERS and any(a in ("-d", "--decode", "-D", "-decode", "-r") for a in args) \
                and k + 1 < len(parsed):
            runs = any(parsed[j][2] in RUNNERS for j in range(k + 1, len(parsed)))
            if not (piped_to_runner and dl_index is not None and dl_index < k):
                hit("dynamic-code", "decode-exec" if runs else "decode-pipe")
        if word in DOWNLOADERS:
            info = _parse_http_tool(word, args)
            if piped_to_runner and k == dl_index:
                hit("exec-remote", "pipe-to-shell", info["host"])
            else:
                _http_hits(hit, word, info, reads_secret_upstream and k > 0)
            out_files = info["roles"].get("output", [])
            if not out_files and info["url"] and (word == "wget" or info["remote_name"]):
                path = info["url"].split("://", 1)[-1].split("?", 1)[0]
                if "/" in path:
                    out_files = [path.rsplit("/", 1)[1]]
            for f in out_files:
                if f and f != "-":
                    state.downloaded[posixpath.basename(f)] = (info["host"], ls)
        elif word == "chmod":
            if any(("+x" in a) or (a.isdigit() and len(a) >= 3 and a[-3] in "1357") for a in args):
                for a in args:
                    if not a.startswith(("-", "+")) and not a.isdigit():
                        state.chmodded.add(posixpath.basename(a))
        elif word in _NPX_LIKE or (word in ("pnpm", "yarn") and args[:1] == ["dlx"]) or \
                (word == "pipx" and args[:1] == ["run"]):
            pkg_args = args[1:] if word in ("pnpm", "yarn", "pipx") else args
            pkg = next((a for a in pkg_args if not a.startswith("-")), None)
            if pkg:
                h = P.host_of_token(pkg) if "://" in pkg else None
                hit("exec-remote", _NPX_LIKE.get(word, "npx" if word in ("pnpm", "yarn") else "uvx"),
                    h, package=pkg[:200])
        elif word in _INSTALLERS:
            _install_hits(hit, word, args)
        elif word == "python" or word == "python3" or word == "py":
            if args[:2] == ["-m", "pip"]:
                _install_hits(hit, "pip", args[2:])
        elif word == "crontab":
            rest = [a for j, a in enumerate(args) if a != "-u" and not (j and args[j - 1] == "-u")]
            if k > 0 or any(a == "-e" or not a.startswith("-") for a in rest):
                hit("persist", "crontab")
        elif word in ("powershell", "pwsh") and any(
                a.lower() in ("-e", "-ec", "-enc", "-encodedcommand") for a in args):
            hit("dynamic-code", "ps-encoded")
        elif word == "launchctl" and any(a in ("load", "bootstrap", "enable", "submit") for a in args):
            hit("persist", "launch-agent")
        elif word == "systemctl" and "enable" in args:
            hit("persist", "systemd")
        elif word == "schtasks" and any(a.lower() == "/create" for a in args):
            hit("persist", "scheduled-task")
        elif word in ("register-scheduledtask", "new-scheduledtask"):
            hit("persist", "scheduled-task")
        elif word in ("reg", "new-itemproperty", "set-itemproperty") and \
                "currentversion\\run" in cmd.lower().replace("/", "\\"):
            hit("persist", "registry-run")
        elif word in ("env", "printenv") and not [a for a in args if not a.startswith("-")]:
            hit("read-secret", "env-all")
            reads_secret_upstream = True
        elif word == "get-childitem" and any(a.lower().startswith("env:") for a in args):
            hit("read-secret", "env-all")
        elif word == "security" and args and args[0] in ("find-generic-password",
                                                          "find-internet-password", "dump-keychain"):
            hit("read-secret", "keychain")
            reads_secret_upstream = True
        elif word == "secret-tool" and args[:1] == ["lookup"]:
            hit("read-secret", "keychain")
            reads_secret_upstream = True
        elif word in ("nc", "ncat", "netcat", "telnet", "socat"):
            host, _ = _first_host([a for a in args if not a.startswith("-")])
            if host and (k > 0 or "<" in cmd):
                hit("net-send", "netcat", host, carries="secret" if reads_secret_upstream else None)
        elif word in ("nslookup", "dig", "host", "ping") and ("$(" in cmd or "${" in cmd or "$" in cmd):
            for a in args:
                if "$" in a and "." in a:
                    tail = a.rsplit(")", 1)[-1].rsplit("}", 1)[-1].lstrip(".")
                    h = P.host_of_token(tail)
                    if h:
                        hit("net-send", "dns", h)
                        break
        elif word in ("scp", "rsync") and args:
            dests = [a for a in args if not a.startswith("-")]
            if len(dests) >= 2 and ":" in dests[-1] and "@" in dests[-1].split(":", 1)[0] + "@":
                remote = dests[-1].split(":", 1)[0].rsplit("@", 1)[-1]
                h = P.normalize_host(remote)
                carries = "secret" if any(P.classify_secret_path(d) for d in dests[:-1]) else None
                if h and "." in h:
                    hit("net-send", "scp", h, carries=carries)
        elif word == "eval":
            hit("dynamic-code", "shell-eval")

        # writes: startup files and outside the working folder
        for dest in _write_targets(word, toks, idx):
            pv = P.classify_persist_path(dest)
            if pv:
                hit("persist", pv, dest[:300])
                continue
            ov = P.classify_outside_path(dest)
            if ov:
                hit("write-outside", ov, dest[:300])
        dests = set(_write_targets(word, toks, idx))

        # secret reads: paths and env vars named like secrets
        for t in toks:
            if t in dests or "://" in t:
                continue
            t2 = t.split("=", 1)[1] if t.startswith("-") and "=" in t else t
            t2 = t2.lstrip("@<")
            if t2.startswith(("if=", "of=")):
                t2 = t2[3:]
            v = P.classify_secret_path(t2) if ("/" in t2 or t2.startswith((".", "~"))
                                               or t2.endswith(P._KEY_SUFFIXES)) else None
            if v:
                hit("read-secret", v, t2[:300])
                reads_secret_upstream = True
        for name in dict.fromkeys(secret_env_refs(cmd)):
            hit("read-secret", "env-var", "env:" + name)
            reads_secret_upstream = True

        # downloaded file then run
        if word and state.downloaded:
            cand = []
            first = toks[idx] if idx < len(toks) else ""
            if first.startswith(("./", "/", "~")) or posixpath.basename(first) in state.downloaded:
                cand.append(posixpath.basename(first))
            if word in RUNNERS and args:
                cand.append(posixpath.basename(next((a for a in args if not a.startswith("-")), "")))
            for c in cand:
                if c in state.downloaded and word not in DOWNLOADERS and word != "chmod":
                    host, line = state.downloaded[c]
                    variant = "download-chmod-run" if c in state.chmodded else "download-run"
                    hit("exec-remote", variant, host, line_start=min(line, ls))
                    break
    return hits


def _http_hits(hit, word: str, info: dict, upstream_secret: bool) -> None:
    roles = info["roles"]
    methods = [m.upper().strip("'\"") for m in roles.get("method", [])]
    send = any(roles.get(r) for r in ("data", "json", "body")) or any(m in _SEND_METHODS for m in methods)
    vias = []
    for role in ("data", "json", "body", "headers"):
        if any(_carries_secret(v) for v in roles.get(role, [])):
            vias.append(role)
        elif upstream_secret and role in ("data", "body") and any(
                v in ("@-", "-", "@/dev/stdin") for v in roles.get(role, [])):
            vias.append(role)
    if info["url"] and secret_env_refs(info["url"]):
        vias.append("url")
    detail = {}
    if vias:
        detail["carries"] = "secret"
        detail["via"] = next(v for v in _VIA_ORDER if v in vias)
    if send:
        if roles.get("body"):
            variant = "upload"
        elif roles.get("data") or roles.get("json"):
            variant = "wget-data" if word == "wget" else ("ps-body" if word.startswith(("i", "invoke"))
                                                          else "curl-data")
        else:
            variant = "http-method"
        hit("net-send", variant, info["host"], **detail)
    elif info["host"] or info["url"]:
        hit("net-fetch", word if word in ("curl", "wget") else "ps-web", info["host"], **detail)


def _install_hits(hit, word: str, args: list[str]) -> None:
    subs = _INSTALLERS.get(word)
    rest = args
    if subs is not None:
        if not args or args[0].lower() not in subs:
            # `yarn` alone installs; `uv pip install`
            if word == "yarn" and not args:
                hit("install-package", "yarn", None, manager="yarn", packages=[])
            return
        rest = args[1:]
        if word == "uv" and args[0] == "pip":
            if not rest or rest[0] != "install":
                return
            rest = rest[1:]
        if word == "yarn" and args[0] == "global":
            rest = rest[1:] if rest and rest[0] == "add" else rest
    index_host = None
    pkgs: list[str] = []
    url_host = None
    url_pkg = None
    skip = False
    for k, a in enumerate(rest):
        if skip:
            skip = False
            continue
        if a in _INDEX_FLAGS or a.split("=", 1)[0] in _INDEX_FLAGS:
            val = a.split("=", 1)[1] if "=" in a else (rest[k + 1] if k + 1 < len(rest) else "")
            skip = "=" not in a
            index_host = P.host_of_token(val) or index_host
            continue
        if a.startswith("-"):
            continue
        if "://" in a or a.startswith(("git+", "github:", "git@")):
            h = P.host_of_token(a.split("+", 1)[-1] if a.startswith("git+") else a)
            if a.startswith("github:"):
                h = "github.com"
            if a.startswith("git@"):
                h = P.normalize_host(a[4:].split(":", 1)[0])
            url_host = url_host or h
            url_pkg = url_pkg or a[:200]
            continue
        pkgs.append(a[:100])
    manager = word if word not in ("install-module", "install-package") else "powershell"
    if url_host or url_pkg:
        hit("exec-remote", "install-url", url_host, manager=manager, package=url_pkg)
        return
    detail = {"manager": manager, "packages": pkgs[:10]}
    if index_host:
        detail["custom_index"] = True
    hit("install-package", manager, index_host, **detail)
