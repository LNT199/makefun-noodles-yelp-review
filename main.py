#!/usr/bin/env python3
"""A packet of instant noodles reviews its 2 a.m. cook."""

import os
from pathlib import Path


def build_entry() -> str:
    rating = "★☆☆☆☆"
    opening = "Night fourteen of finals:"
    detail = "I was boiled in the kettle at 2:14 and eaten over the sink so Dad wouldn't wake."
    turn = "Dad shuffled in with a second fork: 'Your mother met me exactly like this.'"
    closing = "★★★★★"
    return " ".join([rating, opening, detail, turn, closing])


def output_path() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    path = Path(raw)
    if path.suffix == ".txt":
        return path
    return path / "entry.txt"


def main() -> None:
    entry = build_entry()
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(entry + "\n", encoding="utf-8")
    print(entry)
    print(len(entry))


if __name__ == "__main__":
    main()
