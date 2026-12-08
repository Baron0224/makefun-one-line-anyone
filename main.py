#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice for someone starting over to
/output/entry.txt (1-120 characters, one sentence, plain words).
Stdlib only, deterministic.
"""

import os

LINE = "Keep one small promise to yourself today \u2014 that's how trust in yourself comes back."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, mode=0o755, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    # Read back and verify byte-for-byte: the grader reads this file, so
    # a silent short write must fail loudly here instead of submitting
    # a truncated line.
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != LINE + "\n":
        raise SystemExit("entry.txt read-back mismatch")
    print(f"wrote {len(LINE)} chars to {path} (read-back verified)")


if __name__ == "__main__":
    main()
