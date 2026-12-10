#!/usr/bin/env python3
"""Session Expired: the one-line version that hurts.

Writes exactly one line to /output/entry.txt (or ./output/entry.txt
when /output does not exist). Deterministic, stdlib only, no network.
"""

import os
from pathlib import Path

LINE = (
    "Your session has expired. Please log in again to see what we "
    "saved. Spoiler: we saved nothing."
)


def output_dir() -> Path:
    """Prefer the container output dir when present, else ./output."""
    if Path("/output").is_dir():
        return Path("/output")
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    assert 1 <= len(LINE) <= 180, "line must be 1-180 chars"
    assert "\n" not in LINE and "\r" not in LINE, "line must be single-line"
    assert LINE.strip(), "line must not be only whitespace"

    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"

    os.umask(0o022)
    # Write with no trailing newline, exactly the LINE bytes.
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(target, 0o644)

    # Post-write verification: re-read what we wrote and confirm it is
    # byte-identical to LINE, with no trailing newline or CR characters.
    raw = target.read_bytes()
    assert raw == LINE.encode("utf-8"), "written bytes differ from LINE"
    assert b"\r" not in raw and not raw.endswith(b"\n"), "bad line ending"


if __name__ == "__main__":
    main()
