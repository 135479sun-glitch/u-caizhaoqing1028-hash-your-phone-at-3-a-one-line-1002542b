#!/usr/bin/env python3
"""A phone at 3% says its last words, in one sentence.

Stdlib only, offline, byte-identical on every run. The phone
betrays its owner's secret texts and sets a four-minute deadline
for a charger to appear.
"""

import os
from pathlib import Path

CAP = 140

LINE = (
    "I'm at 3%, so tell Marcus his 'don't tell anyone' texts are "
    "screenshot-ready and dying with me unless a charger shows up "
    "in four minutes."
)


def check(candidate: str) -> None:
    """Refuse anything the brief would refuse."""
    if not 1 <= len(candidate) <= CAP:
        raise SystemExit(f"length {len(candidate)} outside 1..{CAP}")
    if "\n" in candidate or candidate != candidate.strip():
        raise SystemExit("exactly one sentence, no padding")
    if candidate.count(".") != 1 or not candidate.endswith("."):
        raise SystemExit("one sentence ending in one full stop")
    for needed in ("3%", "Marcus", "charger", "four minutes"):
        if needed not in candidate:
            raise SystemExit(f"line is missing {needed!r}")


def output_dir() -> Path:
    """MAKEFUN_OUTPUT_DIR wins, then /output, then a local folder."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return Path(chosen)
    shared = Path("/output")
    try:
        shared.mkdir(parents=True, exist_ok=True)
        if os.access(shared, os.W_OK):
            return shared
    except OSError:
        pass
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    check(LINE)
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_bytes(LINE.encode("utf-8"))  # no trailing newline
    os.chmod(target, 0o644)
    print(LINE)
    print(f"[{len(LINE)}/{CAP} chars]")


if __name__ == "__main__":
    main()
