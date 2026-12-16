#!/usr/bin/env python3
"""Write the one-line load-bearing excuse entry.

Gate contract: /output/entry.txt must be UTF-8 text of 1-200 characters,
not only whitespace. This program validates its own line before writing,
so a bad edit fails loudly here instead of silently at the gate.
"""

import os
import sys
from pathlib import Path

# The excuse, authored for this contest. It confesses the temporary hack
# (a fake 'system' user created to unblock one migration), names what now
# depends on it (cron, audit logs, the permission tree), and lands on why
# removal is itself the outage: production would log itself out.
LINE = (
    "I created that fake 'system' user to unblock one migration; now cron, "
    "audit logs and half the permission tree inherit from it, so deleting "
    "it would log production out of itself."
)

MAX_CHARS = 200


def validate(line: str) -> None:
    """Raise ValueError unless the line satisfies the gate and the brief."""
    if not isinstance(line, str):
        raise ValueError("entry must be text")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars; gate allows 1-{MAX_CHARS}")
    # Must round-trip as UTF-8, the encoding the gate checks.
    line.encode("utf-8").decode("utf-8")
    # The brief in miniature: a confession, the dependents that grew around
    # the hack, and the removal cost. Checking each dependent by name keeps
    # a future edit from quietly dropping the load-bearing evidence.
    for needle in ("I created", "cron", "audit logs", "permission tree", "deleting"):
        if needle not in line:
            raise ValueError(f"entry is missing its {needle!r} beat")


def output_path() -> Path:
    """Gate path by default; OUTPUT_PATH overrides it for local testing."""
    override = os.environ.get("OUTPUT_PATH")
    return Path(override) if override else Path("/output/entry.txt")


def main() -> int:
    validate(LINE)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")
    # Read back and re-validate what actually landed on disk.
    written = path.read_text(encoding="utf-8")
    validate(written)
    if written != LINE:
        raise ValueError("written entry differs from the authored line")
    print(f"wrote {len(written)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
