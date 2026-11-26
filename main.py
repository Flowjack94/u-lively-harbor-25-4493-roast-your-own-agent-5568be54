"""Roast Your Own Agent — a one-line roast, built for make.fun.

The joke is kept as three short beats and stitched together at run time.
Before anything is written, the finished line is checked against the
competition gate (1-140 characters, one line, no control or invisible
characters), then it is delivered to $MAKEFUN_OUTPUT_DIR/entry.txt and
read back to prove the bytes on disk match.
"""

import os

# The roast, in three beats. Stitching them in order reproduces the line.
BEATS = {
    "setup": "My agent read 47,000 of my emails, ",
    "turn": "learned nothing, ",
    "punch": "and filed ticket #4821 against itself for wasting my time.",
}

ORDER = ("setup", "turn", "punch")

GATE_MIN = 1
GATE_MAX = 140
FORBIDDEN = ("\u200b", "\ufeff", "\u00ad")


def compose_roast():
    """Stitch the three beats into the finished one-liner."""
    return "".join(BEATS[beat] for beat in ORDER)


def check_gate(line):
    """Refuse any line the gate would reject, before it is written."""
    size = len(line)
    if size < GATE_MIN or size > GATE_MAX:
        raise ValueError(f"roast is {size} chars; gate allows {GATE_MIN}-{GATE_MAX}")
    if line.strip() != line:
        raise ValueError("roast must not start or end with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("roast must be exactly one line")
    if "  " in line:
        raise ValueError("roast must not contain a double space")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("roast must not contain control characters")
    if any(mark in line for mark in FORBIDDEN):
        raise ValueError("roast must not contain invisible characters")
    return line


def deliver(line):
    """Write the roast to the grader's output directory and verify it."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)
    with open(target, "rb") as handle:
        on_disk = handle.read().decode("utf-8")
    if on_disk != line:
        raise ValueError("entry.txt on disk does not match the roast")
    return target


def main():
    deliver(check_gate(compose_roast()))


if __name__ == "__main__":
    main()
