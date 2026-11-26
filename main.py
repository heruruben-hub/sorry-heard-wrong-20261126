#!/usr/bin/env python3
"""Sorry, I Heard That Wrong — make.fun entry.

Writes a single line of apology a smart speaker gives its owner after
mishearing them to /output/entry.txt, after validating it against the
competition gate: UTF-8 text, 1-140 characters, not only white space,
one line.
"""

APOLOGY = (
    "Sorry, I heard 'remind me to call Mum' and told Mum to call you "
    "instead. She has called four times."
)

MAX_CHARS = 140


def _validate(line: str) -> str:
    """Check one apology line against the competition gate and return it."""
    text = line.strip()
    if not text:
        raise SystemExit("apology line is empty")
    if "\n" in text or "\r" in text:
        raise SystemExit("apology line must be a single line")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"apology line is {len(text)} chars, over the {MAX_CHARS} limit"
        )
    return text


def main() -> None:
    line = _validate(APOLOGY)
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
