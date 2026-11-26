"""Fix Human Sleep: Funniest Patch Note.

Writes one line of patch notes announcing that human sleep has been
fixed to ``<MAKEFUN_OUTPUT_DIR>/entry.txt`` (default ``/output``).
The line is validated before it is written: 1-160 UTF-8 characters,
a single line, and no control characters.
"""

import os

ENTRY = (
    "Fixed: sleep no longer wakes you at 3 a.m. to replay every "
    "embarrassing moment since 2009; it now runs uninterrupted "
    "until morning."
)


def validate_entry(line):
    """Check the entry against the gate: 1-160 UTF-8 chars, one line,
    no control characters, and not only whitespace."""
    if not line or line != line.strip():
        raise SystemExit("entry must be non-empty and not only whitespace")
    if len(line) > 160:
        raise SystemExit("entry exceeds 160 characters")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if any(ord(ch) < 32 for ch in line):
        raise SystemExit("entry contains control characters")


def main():
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
