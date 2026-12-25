#!/usr/bin/env python3
"""Bev Texted at 12:07 - one-line backup reindeer naming (<=160 chars)."""
import os
from pathlib import Path

GATE = 160  # competition cap, in characters

ENTRY = (
    "santa's backup is bev. she texted santa at 12:07: "
    "rudolph is here. he brought a lawyer."
)


def candidate_paths():
    paths = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        paths.append(Path(env_dir) / "entry.txt")
    paths.append(Path("/output/entry.txt"))
    paths.append(Path("output/entry.txt"))
    paths.append(Path("./entry.txt"))
    return paths


def main():
    line = ENTRY.strip()
    assert "\n" not in line
    assert 1 <= len(line) <= GATE, len(line)
    line.encode("utf-8")
    for path in candidate_paths():
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(line + "\n", encoding="utf-8")
            assert path.read_text(encoding="utf-8") == line + "\n"
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
