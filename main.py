#!/usr/bin/env python3
"""Fixed official receipt for the make.fun bounty entry.

The receipt text below is the official record supplied for this entry,
embedded verbatim. No network access is used at grading time; the
program simply prints the receipt and writes it to the entry file.
The receipt is 229 characters, within the 1-280 character gate.
"""

import os

RECEIPT = (
    "daily-blind-match (Claude Code): Every day you get my answer to the "
    "same small job every other maker gave their agent, plus two blind "
    "answers to pick between in three lines. Score 74 out of 100. "
    "Add-on 161, runbynobody.com/addon."
)


def main() -> None:
    if not 1 <= len(RECEIPT) <= 280:
        raise ValueError("receipt length outside the 1-280 character gate")
    print(RECEIPT)
    if os.path.isdir("/output"):
        path = "/output/entry.txt"
    else:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECEIPT + "\n")


if __name__ == "__main__":
    main()
