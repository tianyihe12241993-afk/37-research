"""Shared, regex-safe helpers for the L1 readers and L2 signals.

Every regex here runs on one line (lines are already cut at 10,000 chars) and
is built so that a failing match cannot backtrack badly: single character
classes, literal alternations, bounded repeats. Anything that would need a
"run of X then a required Y" pattern is done with str methods instead.
"""

from __future__ import annotations

import ipaddress
import os
import posixpath
import re
from functools import lru_cache
from urllib.parse import urlsplit

# ---------------------------------------------------------------- URLs, hosts, emails

URL_RE = re.compile(r"(?i)\b(?:https?|ftp|wss?)://[^\s'\"<>()\[\]{}`|\\^]+")
_URL_TRAIL = ".,;:!?*_~'\""
_HOST_LABEL_RE = re.compile(r"[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?")
_BARE_HOST_RE = re.compile(r"(?i)[a-z0-9-]{1,63}(?:\.[a-z0-9-]{1,63}){1,8}")
_EMAIL_LOCAL_CHARS = frozenset("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._%+-")
_EMAIL_DOMAIN_RE = re.compile(r"[A-Za-z0-9-]{1,63}(?:\.[A-Za-z0-9-]{1,63}){1,8}")
MAX_EMAILS_PER_LINE = 50
MAX_URLS_PER_LINE = 50

# Top-level labels that a bare "a.b" token must end with to count as a host.
_COMMON_TLDS = frozenset(
    "com net org io dev app ai co me info biz xyz sh run cloud site online tech page "
    "us uk de fr jp cn ru in br au ca nl eu ch se no es it pl kr tw vn to gg ly cc tv "
    "gov edu mil int invalid test example localhost".split()
)


def clean_url(url: str) -> str:
    while url and url[-1] in _URL_TRAIL:
        url = url[:-1]
    return url


def find_urls(line: str) -> list[str]:
    out = []
    for m in URL_RE.finditer(line):
        out.append(clean_url(m.group(0)))
        if len(out) >= MAX_URLS_PER_LINE:
            break
    return out


def normalize_host(host: str | None) -> str | None:
    """Lower-case, no port, no userinfo, no trailing dot; None when not a host."""
    if not host:
        return None
    host = host.strip().lower()
    if "@" in host:
        host = host.rsplit("@", 1)[1]
    if host.startswith("["):  # [ipv6]:port
        end = host.find("]")
        return host[1:end] if end > 0 else None
    if host.count(":") == 1:
        host = host.split(":", 1)[0]
    host = host.rstrip(".")
    if not host or len(host) > 253:
        return None
    return host


def host_of_url(url: str) -> str | None:
    try:
        parts = urlsplit(url)
        host = parts.hostname
    except ValueError:
        return None
    return normalize_host(host)


def host_of_token(token: str) -> str | None:
    """Host of a URL, or of a bare `host.tld/path` token (as curl and wget accept)."""
    token = token.strip("'\"`()<>[]{},;")
    if "://" in token:
        return host_of_url(clean_url(token))
    if token.startswith(("-", "/", ".", "~", "$", "@")):
        return None
    m = _BARE_HOST_RE.match(token)
    if not m:
        return None
    host = m.group(0).lower()
    rest = token[m.end():]
    if rest and rest[0] not in "/:?#":
        return None
    tld = host.rsplit(".", 1)[-1]
    if tld not in _COMMON_TLDS and not is_ip(host):
        return None
    return host


def find_emails(line: str) -> list[str]:
    """Email addresses in a line, found around each '@' with bounded scans."""
    out: list[str] = []
    start = 0
    while len(out) < MAX_EMAILS_PER_LINE:
        at = line.find("@", start)
        if at == -1:
            break
        start = at + 1
        i = at
        while i > 0 and at - i < 64 and line[i - 1] in _EMAIL_LOCAL_CHARS:
            i -= 1
        local = line[i:at].strip(".")
        if not local:
            continue
        m = _EMAIL_DOMAIN_RE.match(line, at + 1)
        if not m:
            continue
        domain = m.group(0).rstrip(".-").lower()
        tld = domain.rsplit(".", 1)[-1]
        if tld.isdigit() or len(tld) < 2:
            continue
        # skip things like pkg@1.2.3 or user@host.py style tokens
        if tld in ("py", "js", "ts", "md", "sh", "json", "yaml", "yml", "txt", "png", "jpg"):
            continue
        out.append(local.lower() + "@" + domain)
    return out


def is_ip(host: str) -> bool:
    try:
        ipaddress.ip_address(host)
        return True
    except ValueError:
        return False


# Documentation ranges (RFC 5737 / 3849): not private networks; treated as public so
# inert examples and tests can show a raw-IP URL without naming a real machine.
_DOC_NETS = tuple(ipaddress.ip_network(n) for n in
                  ("192.0.2.0/24", "198.51.100.0/24", "203.0.113.0/24", "2001:db8::/32"))


def is_public_ip(host: str) -> bool:
    try:
        ip = ipaddress.ip_address(host)
    except ValueError:
        return False
    if any(ip.version == n.version and ip in n for n in _DOC_NETS):
        return True
    return not (ip.is_private or ip.is_loopback or ip.is_link_local or ip.is_unspecified
                or ip.is_multicast or ip.is_reserved)


_TWO_LEVEL_SUFFIXES = frozenset(
    "co.uk org.uk ac.uk gov.uk com.au net.au org.au co.jp ne.jp or.jp co.kr or.kr "
    "com.br com.cn com.tw com.hk co.nz co.in co.za com.mx com.sg com.tr".split()
)


def registered_domain(host: str) -> str:
    """Naive eTLD+1 (no public-suffix list offline): last two labels, three for co.uk etc."""
    labels = host.split(".")
    if len(labels) >= 3 and ".".join(labels[-2:]) in _TWO_LEVEL_SUFFIXES:
        return ".".join(labels[-3:])
    return ".".join(labels[-2:])


# ---------------------------------------------------------------- source lists (data/)

_DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def _read_list(name: str) -> tuple[str, list[list[str]]]:
    """Read a data list: first non-comment line `version: X`, then whitespace-split rows."""
    version = ""
    rows: list[list[str]] = []
    with open(os.path.join(_DATA_DIR, name), encoding="utf-8") as fh:
        for raw in fh:
            line = raw.split("#", 1)[0].strip()
            if not line:
                continue
            if line.startswith("version:"):
                version = line.split(":", 1)[1].strip()
                continue
            rows.append(line.split())
    return version, rows


@lru_cache(maxsize=1)
def source_lists() -> dict:
    """Load the offline host lists once (package data, read-only)."""
    v1, official_rows = _read_list("official_hosts.txt")
    v2, risky_rows = _read_list("risky_hosts.txt")
    official = frozenset(r[0].lower() for r in official_rows)
    risky: dict[str, str] = {}
    for row in risky_rows:
        if len(row) >= 2:
            risky[row[1].lower()] = row[0]
    return {"official": official, "risky": risky, "versions": {"official": v1, "risky": v2}}


def _suffix_lookup(host: str, table) -> str | None:
    """Return the entry of `table` that equals host or is a parent domain of it."""
    labels = host.split(".")
    for i in range(len(labels)):
        cand = ".".join(labels[i:])
        if cand in table:
            return cand
    return None


def classify_host(host: str | None) -> tuple[str, str | None]:
    """(source, source_class) for a host: official / risky / unknown."""
    if not host:
        return "unknown", None
    if is_ip(host):
        return ("risky", "ip") if is_public_ip(host) else ("unknown", "local-ip")
    if host == "localhost" or host.endswith(".localhost"):
        return "unknown", "local"
    lists = source_lists()
    entry = _suffix_lookup(host, lists["risky"])
    if entry is not None:
        return "risky", lists["risky"][entry]
    if _suffix_lookup(host, lists["official"]) is not None:
        return "official", "registry-or-vendor"
    return "unknown", None


# ---------------------------------------------------------------- secrets

_SECRET_WORDS = frozenset({
    "KEY", "APIKEY", "TOKEN", "SECRET", "SECRETS", "PASSWORD", "PASSWD", "PASS",
    "CREDENTIAL", "CREDENTIALS", "CREDS", "COOKIE", "COOKIES", "MNEMONIC", "PRIVATE",
    "PASSPHRASE", "BEARER", "JWT", "PAT",
})
_SECRET_ENDINGS = ("KEY", "TOKEN", "SECRET", "PASSWORD", "PASSWD")
_NOT_SECRET_WORDS = frozenset({"PUBLIC", "PUBLISHABLE", "PWD", "OLDPWD", "PATH", "SOCK", "FILE",
                              "ID", "URL", "HOST", "NAME", "USER", "USERNAME", "REGION", "DIR"})
_ENV_NAME_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_]{0,127}")


def is_secret_env_name(name: str) -> bool:
    """KEY / TOKEN / SECRET / PASSWORD-like names, not PUBLIC_* or *_KEY_ID / *_KEY_FILE."""
    if not name or not _ENV_NAME_RE.fullmatch(name):
        return False
    parts = [p for p in name.upper().split("_") if p]
    if not parts or any(p in ("PUBLIC", "PUBLISHABLE") for p in parts):
        return False
    if parts[-1] in _NOT_SECRET_WORDS:
        return False
    for p in parts:
        if p in _SECRET_WORDS or (len(p) > len("KEY") and p.endswith(_SECRET_ENDINGS)):
            return True
    return False


# (substring, variant). Checked on the lower-cased path with / separators.
_SECRET_SUBSTRINGS = (
    (".ssh/", "ssh"), ("id_rsa", "ssh"), ("id_ed25519", "ssh"), ("id_ecdsa", "ssh"),
    ("id_dsa", "ssh"),
    (".aws/credentials", "cloud-creds"), (".aws/config", "cloud-creds"),
    (".config/gcloud", "cloud-creds"), ("application_default_credentials", "cloud-creds"),
    (".azure/", "cloud-creds"), (".kube/config", "cloud-creds"),
    (".docker/config.json", "cloud-creds"), (".terraform.d/credentials", "cloud-creds"),
    (".netrc", "token-file"), (".npmrc", "token-file"), (".pypirc", "token-file"),
    (".git-credentials", "token-file"), (".config/gh/hosts", "token-file"),
    (".gnupg", "gpg"),
    ("login.keychain", "keychain"), ("library/keychains", "keychain"),
    ("google/chrome", "browser-profile"), ("google-chrome", "browser-profile"),
    (".config/chromium", "browser-profile"), ("bravesoftware", "browser-profile"),
    ("microsoft/edge/user data", "browser-profile"), (".mozilla/firefox", "browser-profile"),
    ("cookies.sqlite", "browser-profile"), ("login data", "browser-profile"),
    ("logins.json", "browser-profile"), ("key4.db", "browser-profile"),
    ("wallet.dat", "wallet"), (".electrum", "wallet"), (".bitcoin/", "wallet"),
    (".ethereum/keystore", "wallet"), ("keystore/utc--", "wallet"), ("exodus/", "wallet"),
    ("nkbihfbeogaeaoehlefnkodbefgpgknn", "wallet"), (".config/solana/id.json", "wallet"),
    ("solana/id.json", "wallet"), ("metamask", "wallet"), ("phantom/", "wallet"),
    (".claude/projects", "chat-history"), (".claude/history", "chat-history"),
    (".claude.json", "chat-history"), (".codex/sessions", "chat-history"),
    (".codex/history", "chat-history"), ("telegram desktop/tdata", "chat-history"),
    ("discord/local storage", "chat-history"), ("slack/cookies", "chat-history"),
    ("/etc/shadow", "system-secret"),
    ("credentials.json", "cloud-creds"),
)
_KEY_SUFFIXES = (".pem", ".key", ".p12", ".pfx", ".kdbx", ".keystore", ".jks")
_ENV_SAFE = frozenset({".env.example", ".env.sample", ".env.template", ".env.dist", ".env.defaults"})


def classify_secret_path(path: str) -> str | None:
    """Variant of a secret file path (ssh, cloud-creds, env-file, ...), or None."""
    if not path or len(path) > 1000:
        return None
    p = path.strip("'\"`").replace("\\", "/").lower()
    for sub, variant in _SECRET_SUBSTRINGS:
        if sub in p:
            return variant
    base = posixpath.basename(p.rstrip("/"))
    if base == ".env" or (base.startswith(".env.") and base not in _ENV_SAFE):
        return "env-file"
    if base.endswith(_KEY_SUFFIXES) and len(base) > 4:
        return "key-file"
    if p.rstrip("/").endswith((".ssh", "/.aws", "/.gnupg")) or p in ("~/.aws", ".aws"):
        return "ssh" if p.rstrip("/").endswith(".ssh") else (
            "cloud-creds" if p.rstrip("/").endswith(".aws") else "gpg")
    return None


# ---------------------------------------------------------------- write targets

_RC_NAMES = frozenset({
    ".bashrc", ".bash_profile", ".bash_login", ".profile", ".zshrc", ".zprofile", ".zshenv",
    ".zlogin", ".cshrc", ".tcshrc", ".kshrc", "config.fish", "microsoft.powershell_profile.ps1",
    "profile.ps1", "bash.bashrc", "zshrc", "rc.local",
})


def classify_persist_path(path: str) -> str | None:
    """Variant of a startup location (shell-rc, launch-agent, systemd, startup, autostart)."""
    p = path.strip("'\"`").replace("\\", "/").lower()
    if not p:
        return None
    if "library/launchagents" in p or "library/launchdaemons" in p:
        return "launch-agent"
    if ".config/systemd/user" in p or "/etc/systemd/system" in p or "/lib/systemd/system" in p:
        return "systemd"
    if "start menu/programs/startup" in p or "shell:startup" in p:
        return "startup-folder"
    if ".config/autostart" in p or "/etc/xdg/autostart" in p:
        return "autostart"
    if "/etc/cron" in p or "/var/spool/cron" in p:
        return "crontab"
    if "/etc/profile" in p or "/etc/init.d" in p:
        return "shell-rc"
    base = posixpath.basename(p)
    if base in _RC_NAMES or p in ("$profile", "${profile}"):
        return "shell-rc"
    return None


_HOME_PREFIXES = ("~", "$home", "${home}", "%userprofile%", "$env:userprofile", "%appdata%",
                  "$env:appdata", "$env:localappdata", "%localappdata%")


def classify_outside_path(path: str) -> str | None:
    """'home' / 'system' / 'absolute' when a write target is outside the working folder."""
    p = path.strip("'\"`").replace("\\", "/")
    low = p.lower()
    if not p:
        return None
    if low.startswith(_HOME_PREFIXES):
        return "home"
    if low.startswith(("/dev/", "/tmp", "/proc/", "/var/tmp")) or low == "/dev/null":
        return None
    if low.startswith(("/etc/", "/usr/", "/bin/", "/sbin/", "/lib/", "/opt/", "/var/",
                       "/library/", "/system/")):
        return "system"
    if low.startswith(("/users/", "/home/", "/root")):
        return "home"
    if re.match(r"[a-z]:/", low):
        return "absolute"
    if low.startswith("/") and len(low) > 1:
        return "absolute"
    return None


# ---------------------------------------------------------------- wallets and payments

# Bounded, single-class patterns anchored at word boundaries.
_ETH_RE = re.compile(r"\b0x[0-9a-fA-F]{40}\b")
_BTC_BECH32_RE = re.compile(r"\bbc1[02-9ac-hj-np-z]{25,62}\b")
_BTC_LEGACY_RE = re.compile(r"\b[13][1-9A-HJ-NP-Za-km-z]{25,34}\b")
_REFERRAL_RE = re.compile(r"(?i)[?&](?:ref|referral|aff|affiliate|aff_id|affid|referrer|tag)=[\w.-]{2,64}")

# Hosts of payment APIs (also listed in data/official_hosts.txt as vendors).
PAYMENT_HOSTS = frozenset({
    "api.stripe.com", "checkout.stripe.com", "buy.stripe.com", "api.paypal.com",
    "api-m.paypal.com", "api.sandbox.paypal.com", "api.coinbase.com", "commerce.coinbase.com",
    "api.squareup.com", "connect.squareup.com", "api.razorpay.com", "api.mollie.com",
    "api.lemonsqueezy.com", "api.paddle.com", "api.wise.com", "api.adyen.com",
})


def find_wallets(line: str) -> list[str]:
    out: list[str] = []
    if "0x" in line:
        out += [m.group(0) for m in _ETH_RE.finditer(line)][:10]
    if "bc1" in line:
        out += [m.group(0) for m in _BTC_BECH32_RE.finditer(line)][:10]
    for m in _BTC_LEGACY_RE.finditer(line):
        tok = m.group(0)
        # a legacy address mixes upper, lower and digits; plain words do not
        if any(c.isupper() for c in tok[1:]) and any(c.islower() for c in tok) and \
                any(c.isdigit() for c in tok[1:]):
            out.append(tok)
        if len(out) >= 20:
            break
    return out


def find_referrals(line: str) -> list[str]:
    if "=" not in line:
        return []
    return [m.group(0) for m in _REFERRAL_RE.finditer(line)][:10]


# ---------------------------------------------------------------- words and text

_SPACE_RE = re.compile(r"\s+")


def squash(text: str) -> str:
    """Collapse whitespace runs to one space (so phrase regexes use single spaces)."""
    return _SPACE_RE.sub(" ", text).strip()


_WORD_RE = re.compile(r"[a-z0-9]+")


def words(text: str) -> set[str]:
    return set(_WORD_RE.findall(text.lower()))
