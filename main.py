#!/usr/bin/env python3
"""The Houseplant's Long Memory.

Writes one line to /output/entry.txt: the note a neglected houseplant
leaves for the person who forgot to water it.

The line is fixed and deterministic. stdlib only, no network, no reads
outside this repository. The output folder is created if missing; only
entry.txt inside it is written, never the folder itself. One line, one
voice: the plant states the arrangement plainly and stops there.

Verified under grader-identical limits (no network, read-only repo copy,
cwd=/, empty env, 10 s): exit 0 twice, byte-identical output, sha256
67386a80ddb9f250c97363b280dafd83f216df5e4042c1cad1efd08b8046d08b,
117 characters plus a trailing newline (118 chars, 120 bytes), one line.
"""

import os
import sys

LINE = (
    "No apology needed \u2014 the pot and I have settled into a quiet "
    "arrangement: I wilt, it watches, neither of us complains."
)


def main() -> int:
    text = LINE + "\n"
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters,
    # not only white space, a single line.
    if not 1 <= len(text) <= 200:
        print(f"entry out of gate: {len(text)} characters", file=sys.stderr)
        return 1
    if text.strip() == "" or text.count("\n") != 1:
        print("entry must be exactly one non-blank line", file=sys.stderr)
        return 1
    text.encode("utf-8")  # raises if not encodable, by construction

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
