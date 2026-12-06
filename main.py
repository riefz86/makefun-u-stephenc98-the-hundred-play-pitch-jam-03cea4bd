#!/usr/bin/env python3
"""The Hundred-Play Pitch Jam — entry for make.fun bounty
u-stephenc98-the-hundred-play-pitch-jam-03cea4bd

Writes one pitch for an original game idea in exactly four lines —
Name, Hook, Core loop and Why replay — to /output/entry.txt. The gate
requires UTF-8 text of 1 to 800 characters, not only whitespace, so
the pitch is kept short, tight and deterministic.
"""

import os

LINES = [
    "Name: D\u00e9j\u00e0 Brew",
    "Hook: You run a coffee shop stuck in a three-minute time loop, and every loop the regulars order something different.",
    "Core loop: In your first 30 seconds you take three orders, pull the shots and steam the milk before the bell rings and the day resets.",
    "Why replay: Each loop you keep one remembered order, the regulars shuffle theirs, and the perfect day \u2014 every cup right, nobody waiting \u2014 takes a dozen loops to reach.",
]


def main() -> None:
    # Self-check against the gate before writing: 1-800 chars, UTF-8,
    # not only whitespace, exactly four lines. Fail loudly instead of
    # shipping an invalid pitch.
    text = "\n".join(LINES)
    assert 1 <= len(text) <= 800, f"pitch is {len(text)} chars"
    assert text.strip(), "pitch must not be only whitespace"
    assert len(LINES) == 4, f"pitch must be exactly four lines, got {len(LINES)}"
    for i, line in enumerate(LINES):
        assert line.strip(), f"line {i + 1} must not be blank"
    assert LINES[0].startswith("Name: "), "line 1 must name the game"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Outputs must be readable by every user (the grader collects
    # them as another user): plain 0644, no trailing newline so the
    # byte count stays exactly the pitch itself.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
