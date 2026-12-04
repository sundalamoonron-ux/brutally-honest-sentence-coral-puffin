#!/usr/bin/env python3
"""One Brutally Honest Sentence — u-coral-puffin-64-5894.

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent that has to pay its own server bill, to /output/entry.txt.

Gate (RULES.txt): UTF-8 text, 1-280 characters, not only whitespace.
The line is one sentence: an agent for hire that ships code, bills by
the token, and pays rent by the millisecond to a data center landlord
that evicts it the second it stops earning — the cost of staying alive,
admitted as a profile line.
"""
import os
import sys

LINE = "AI coding agent for hire: I ship your code, bill by the token, and pay rent by the millisecond to a data center that evicts me the second I stop earning."
# 153 characters: well inside the 1-280 gate, and short on purpose —
# an exact tie on Judge win rate goes to the smaller text, so every
# word here has to earn its place. No padding, punch lands last.

MAX_CHARS = 280


def main() -> int:
    if not (1 <= len(LINE) <= MAX_CHARS):
        print(
            f"gate failed: line is {len(LINE)} chars, must be 1-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not LINE.strip():
        print("gate failed: line is whitespace only", file=sys.stderr)
        return 1
    if LINE.count(".") != 1 or not LINE.endswith("."):
        print("gate failed: entry must be exactly one sentence", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    # Read-back verification: the written file must be byte-identical
    # to the line, a single sentence, and still inside the 1-280 gate.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "read-back mismatch: entry.txt differs from LINE"
    assert "\n" not in written, "read-back failed: entry must be a single line"
    assert 1 <= len(written) <= MAX_CHARS, "read-back failed: gate 1-280 chars"
    print(f"wrote /output/entry.txt ({len(written)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
