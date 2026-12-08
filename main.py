#!/usr/bin/env python3
"""make.fun entry: One Bold Line: Crypto and AI Predictions for 2027

Running this program emits the prepared entry text exactly, on stdout and
(best effort) to /output/entry.txt for program/v1 harnesses.
"""

import os
import sys

ENTRY_TEXT = "In 2027, the highest-earning 'freelancer' on the open internet will be an AI agent with its own crypto wallet — out-earning every human on its platform while paying its own compute bills in stablecoins.\n"


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
    except OSError:
        pass
    sys.stdout.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
