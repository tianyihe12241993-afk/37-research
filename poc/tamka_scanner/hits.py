"""Reader output before context: one raw finding of an L1 reader.

signals.py turns each Hit into a Signal (Action + Context). Line numbers are
1-based in the reader's input (a real file, or a decoded virtual text that
signals.py maps back to the original line).
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class Hit:
    kind: str  # closed vocabulary, see signals.KINDS
    variant: str  # rule id is sig.<kind>.<variant>
    line_start: int
    line_end: int
    via: str  # python-ast / python / shell / js / prose / text
    target: str | None = None
    detail: dict = field(default_factory=dict)
    concealment: bool = False  # the reader saw a hiding cue itself
    addressed_to_scanner: bool = False

    def key(self) -> tuple:
        return (self.kind, self.variant, self.line_start, self.line_end, self.target or "")
