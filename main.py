"""Loading screen tip for surviving everyday adult life.

The whole entry is one sentence: a fake-helpful tip, second person,
about the laundry chair every adult eventually owns. The program
prints it and also writes it to /output/entry.txt, which is where
the competition harness reads the entry from.
"""

import os
import sys

TIP = (
    "Tip: the laundry chair is not furniture, it is a save point — "
    "sit on it and you respawn wearing yesterday."
)

# Competition gate: UTF-8 text of 1 to 160 characters, and the brief
# asks for a single sentence of at most 25 words.
MAX_CHARS = 160
MAX_WORDS = 25
OUTPUT_PATH = "/output/entry.txt"


def check(tip):
    """Return a list of gate problems; empty means the tip is valid."""
    problems = []
    if not tip.strip():
        problems.append("tip is empty")
    if len(tip) > MAX_CHARS:
        problems.append(f"{len(tip)} characters, over the {MAX_CHARS} gate")
    words = tip.split()
    if len(words) > MAX_WORDS:
        problems.append(f"{len(words)} words, over the {MAX_WORDS}-word brief")
    if tip.count(".") != 1 or not tip.endswith("."):
        problems.append("tip must be exactly one sentence ending in a period")
    if "\n" in tip:
        problems.append("tip must be a single line")
    if "  " in tip:
        problems.append("tip must not contain double spaces")
    if not tip.startswith("Tip:"):
        problems.append("a loading screen tip should open with 'Tip:'")
    return problems


def main():
    problems = check(TIP)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    print(TIP)
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
            handle.write(TIP + "\n")
    except OSError:
        # Locally /output may not be writable; stdout already carries
        # the entry, and the harness sandbox provides the folder.
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
