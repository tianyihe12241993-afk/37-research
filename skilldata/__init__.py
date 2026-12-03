"""skilldata: collect, register and manage agent-skill data for the scanner project.

Standard library only. Store root = $SKILLDATA_STORE (default /home/dev/work/37/store).
Skill content is untrusted data: this package reads it as bytes, hashes it and writes
text copies; it never executes, imports or follows anything inside it.
Spec: design/DATA_WORKSPACE_V1_KO.md.
"""
__version__ = "0.1.0"
