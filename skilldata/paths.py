"""Store layout. Every store path in the registry is relative to store_root()
unless it starts with '/' (only tier H, which lives in the repo)."""
import datetime as dt
import os

DEFAULT_STORE = "/home/dev/work/37/store"
REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # 37-research


def store_root():
    return os.environ.get("SKILLDATA_STORE", DEFAULT_STORE)


def sp(*parts):
    """Absolute path inside the store."""
    return os.path.join(store_root(), *parts)


def registry_db():
    return sp("registry", "skills.db")


def rel(path):
    """Store-relative path for the registry (absolute if outside the store)."""
    root = os.path.realpath(store_root())
    rp = os.path.realpath(path)
    if rp == root or rp.startswith(root + os.sep):
        return os.path.relpath(rp, root)
    return rp


def resolve(store_path):
    return store_path if store_path.startswith("/") else sp(store_path)


def now():
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")


def utc_date():
    return dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d")


def iso_ms(ms):
    if not ms:
        return None
    return dt.datetime.fromtimestamp(ms / 1000, dt.timezone.utc).isoformat(timespec="seconds")


LAYOUT_DIRS = ["registry", "raw/github", "raw/clawhub", "raw/datasets", "quarantine", "views", "logs", "runs"]


def ensure_layout():
    for d in LAYOUT_DIRS:
        os.makedirs(sp(d), exist_ok=True)
