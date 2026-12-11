#!/usr/bin/env python3
"""Write one checkable prediction about Bitcoin and AI agents in 2027.

The program is deterministic: it always writes the same single line,
makes no network calls, and reads no clock or random input.
"""

import os

LINE = "By 31 December 2027, at least one AI agent will have paid for a real service in bitcoin without a human approving that payment, and the proof will surface as a receipt, not a launch announcement."


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
