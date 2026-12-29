#!/usr/bin/env python3
"""The umbrella, inside out, defends its honour.

It flipped over the puddle because the gust came from behind on the
way to the 9:15, and it turned to face the wind, which is what a
professional does. Shameless, specific, and for half a second almost
reasonable: the excuse sounds like conduct, not collapse.
"""

import os
import sys

EXCUSE = (
    "I flipped inside out over the puddle because the gust came from "
    "behind on the way to your 9:15 and I turned to face it, which is "
    "what a professional does."
)
CAP = 200


def check(text):
    if "\n" in text or "\r" in text:
        return "the excuse spilled past one line"
    if text != text.strip() or not text:
        return "the excuse is empty or padded"
    if len(text) > CAP:
        return "excuse is %d chars, cap is %d" % (len(text), CAP)
    if "puddle" not in text or "9:15" not in text:
        return "the excuse lost its storm detail"
    return None


def main():
    fault = check(EXCUSE)
    if fault:
        print(fault, file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as out:
        out.write(EXCUSE)
    with open(path, encoding="utf-8", newline="") as back:
        if back.read() != EXCUSE:
            print("entry.txt does not read back as the excuse", file=sys.stderr)
            return 1
    print("umbrella, professionally inside out: %d chars" % len(EXCUSE))
    return 0


if __name__ == "__main__":
    sys.exit(main())
