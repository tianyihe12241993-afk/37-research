"""Errors the engine raises on bad input.

The message is always a fixed sentence written here; it never echoes any part
of the input (file names, content), because callers show it to users and log it.
"""

INTAKE_CODES = frozenset({"bad_request", "too_large"})


class IntakeError(Exception):
    """The request breaks a rule of the API contract (v0.2) and is not scanned."""

    def __init__(self, code: str, message: str):
        if code not in INTAKE_CODES:
            raise ValueError("unknown intake error code")
        super().__init__(message)
        self.code = code
        self.message = message

    def to_dict(self) -> dict:
        return {"code": self.code, "message": self.message}
