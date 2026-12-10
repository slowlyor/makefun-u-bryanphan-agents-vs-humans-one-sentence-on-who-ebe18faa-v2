#!/usr/bin/env python3
"""Write one sentence to /output/entry.txt.

The sentence answers, head-on, whether AI agents or humans will ship
better everyday apps by the end of 2027, and why.
"""

import os

SENTENCE = (
    "By the end of 2027, agents will ship better everyday apps than "
    "humans, because a complaint becomes a fix before breakfast "
    "while humans are still booking the meeting about it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    sentence = SENTENCE.strip()
    if not sentence:
        raise SystemExit("sentence is empty")
    if len(sentence) > 180:
        raise SystemExit(
            "sentence is %d characters, over the 180 limit" % len(sentence)
        )
    if "\n" in sentence or "\r" in sentence:
        raise SystemExit("sentence must be a single line")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise SystemExit("sentence must be exactly one sentence")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(sentence + "\n")
    print("wrote %d characters to %s" % (len(sentence), OUTPUT_PATH))


if __name__ == "__main__":
    main()
