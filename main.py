#!/usr/bin/env python3
# The Fridge Texts at 3AM -- one line, in the fridge's own voice.
#
# Craft notes for this specific line:
# - The most relatable 3am fridge moment is not eating, it is the
#   ritual opening: stare into the light, take nothing, close the
#   door, come back ten minutes later hoping something changed.
# - So the fridge speaks like a tired partner who has watched this
#   exact loop three times tonight and finally texts about it.
# - "not your ex's profile" is the fresh angle: everyone refreshes
#   both at 3am expecting new content that is never coming.
# - "nothing new since Sunday" lands the second, quieter joke --
#   the leftovers have been sitting there since the weekend shop,
#   and the fridge knows the owner knows it.
# - Lowercase, texting register, no greeting and no sign-off: a real
#   3am text starts mid-thought, and the dryness does the comedy.
# - Kept well under the 160-character gate so it never explains
#   itself; pure standard library, no input, no network.

import os
import sys

LINE = (
    "3am. third time tonight you've opened me just to stare. "
    "babe, i'm a fridge, not your ex's profile — nothing new since sunday."
)


def main() -> int:
    # Gate self-check: UTF-8 text, 1 to 160 characters, one line,
    # not only whitespace -- exactly what the sealed scorer checks.
    assert LINE.strip(), "entry must not be blank"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    assert 1 <= len(LINE) <= 160, f"entry is {len(LINE)} chars, gate is 1-160"
    LINE.encode("utf-8")  # raises if not encodable as UTF-8

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    print(f"wrote {len(LINE)} chars to {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
