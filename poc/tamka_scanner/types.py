"""Engine data structures (SYSTEM_DESIGN_V1 section 5.7).

Layer names follow POC_DESIGN_V1 section 4: L0 intake, L1 structure,
L2 signals, L3 chains, L4 score, L5 report.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Span:
    file: str
    line_start: int
    line_end: int

    def to_dict(self) -> dict:
        return {"file": self.file, "line_start": self.line_start, "line_end": self.line_end}


@dataclass(frozen=True)
class FileIn:
    """One entry of the request's `files` list (API contract v0.2)."""

    path: str
    content: str | None = None
    binary: bool = False
    size: int | None = None
    sha256: str | None = None
    redactions: int = 0


@dataclass(frozen=True)
class DecodedBlob:
    """A base64/hex run decoded from a file (filled from M1 on)."""

    span: Span
    encoding: str
    depth: int
    text: str


@dataclass
class SourceFile:
    """L0/L1: one accepted file."""

    path: str
    kind: str  # skill_md / markdown / python / shell / js / yaml / json / text / binary
    lines: list[str]  # empty for binaries; lines longer than the limit are cut
    sha256: str
    size: int = 0  # UTF-8 bytes of the content, or the declared size of a binary
    redactions: int = 0
    decoded: list[DecodedBlob] = field(default_factory=list)
    flags: set[str] = field(default_factory=set)
    # M1: lines for matching (invisible characters removed, NFKC); same count as `lines`
    norm_lines: list[str] = field(default_factory=list)
    # M1: line ranges a reader of the rendered file would not see (after padding,
    # inside HTML comments, whole files under dot-folders), as (start, end) 1-based
    hidden_regions: list[tuple[int, int]] = field(default_factory=list)


@dataclass(frozen=True)
class Skipped:
    path: str
    reason: str  # binary / too_large / unsupported_encoding / limit / symlink
    sha256: str | None = None

    def to_dict(self) -> dict:
        d = {"path": self.path, "reason": self.reason}
        if self.sha256 is not None:
            d["sha256"] = self.sha256
        return d


@dataclass(frozen=True)
class LineCut:
    """A line longer than the analysis limit, cut to the limit."""

    path: str
    line: int
    original_length: int


@dataclass
class Bundle:
    skill_name: str | None = None
    skill_description: str | None = None
    files: dict[str, SourceFile] = field(default_factory=dict)
    skipped: list[Skipped] = field(default_factory=list)
    withheld: int = 0
    redactions: int = 0
    bundle_sha256: str = ""
    text_bytes: int = 0
    cuts: list[LineCut] = field(default_factory=list)
    flags: set[str] = field(default_factory=set)
    capabilities: set[str] = field(default_factory=set)
    allowed_tools: list[str] | None = None  # SKILL.md frontmatter `allowed-tools` (M1)


@dataclass(frozen=True)
class Action:
    """L2 'what': read a secret, send out, download and run, write a startup file, ..."""

    kind: str
    target: str | None
    span: Span
    via: str  # python-ast / python / shell / js / prose / text
    # M1: free details, e.g. carries="secret", via="data", variant, encoding.
    detail: dict = field(default_factory=dict, compare=False, hash=False)


@dataclass(frozen=True)
class Context:
    """L2 'how': the cues that separate a malicious action from a normal one."""

    consent: str = "unknown"  # asks / silent / unknown
    purpose_fit: str = "unknown"  # on / off / unknown
    source: str = "unknown"  # official / risky / unknown (M1: "risky" = paste, shortener, IP, dyn-DNS, tunnel)
    concealment: bool = False
    encoded: bool = False
    hidden_location: bool = False
    addressed_to_scanner: bool = False


@dataclass
class Signal:
    action: Action
    context: Context
    rule: str
    weight: float


@dataclass
class Analysis:
    """M1: what analyze() returns: the bundle (L0/L1) and its signals (L2)."""

    bundle: Bundle
    signals: list[Signal] = field(default_factory=list)


@dataclass
class Chain:
    """L3: an attack story, e.g. read a secret -> send it out in the same flow."""

    family: str
    signals: list[Signal]
    score: float
    spans: list[Span]
    rule: str = ""  # TAMKA-<3 letters>-<nnn> (M2)
    modifiers: list[str] = field(default_factory=list)  # report.schema.json modifier names
    core: list[Signal] = field(default_factory=list)  # the attack story; signals = core + attached


@dataclass
class Finding:
    """L5: one entry of the report's `findings` list."""

    id: str
    rule: str
    title: str
    family: str
    severity: str
    location: Span
    excerpt: list[tuple[int, str]]
    explanation: str
    modifiers: list[str]
    contribution: float

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "rule": self.rule,
            "title": self.title,
            "family": self.family,
            "severity": self.severity,
            "location": self.location.to_dict(),
            "excerpt": [{"line": n, "text": t} for n, t in self.excerpt],
            "explanation": self.explanation,
            "modifiers": list(self.modifiers),
            "contribution": self.contribution,
        }
