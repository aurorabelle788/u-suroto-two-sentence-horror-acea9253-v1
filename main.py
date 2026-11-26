"""Two-Sentence Horror — entry program.

Writes one original two-sentence horror story to /output/entry.txt.
Deterministic, stdlib only, no network, no reads outside this repo.

The story is validated before it is written: exactly two sentences
(two terminal periods, no other sentence-ending punctuation) and
1-400 characters, matching the sealed gate scorer's checks.
"""

import os
import re

STORY = (
    "My dog has barked at the empty corner of our bedroom "
    "every night since we moved in. "
    "Tonight he stopped barking, and something in the corner "
    "wagged its tail back."
)


def validate(text: str) -> None:
    """Fail loudly rather than ever writing an invalid entry."""
    if not (1 <= len(text) <= 400):
        raise ValueError(f"story is {len(text)} characters, must be 1-400")
    if text != text.strip() or not text:
        raise ValueError("story must not be only whitespace")
    if len(re.findall(r"[.!?]", text)) != 2 or not text.endswith("."):
        raise ValueError("story must be exactly two sentences")


def main() -> None:
    validate(STORY)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
