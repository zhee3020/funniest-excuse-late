#!/usr/bin/env python3
"""Entry for make.fun 'One Line: The Funniest Excuse for Being Late'.

Writes one line to entry.txt (gate: UTF-8, 1-200 chars).
"""
import os

ENTRY = (
    "Sorry I'm late - my alarm and I disagreed about what 'snooze' means, "
    "and it won by knockout in the ninth round."
)


def validate(text: str) -> None:
    """Gate check: non-blank UTF-8 text of at most 200 characters."""
    assert text.strip() and len(text) <= 200, f"gate: {len(text)} chars"


def main() -> None:
    validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
