#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — a make.fun bounty entry.

Writes the one line a GPS says out loud at the moment it finally gives up
on you, to /output/entry.txt. Python 3.13, standard library only.
"""

import os

LINE = "I knew six miles ago this wasn't where you wanted to go. I stayed quiet to see how far you'd follow me."

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
