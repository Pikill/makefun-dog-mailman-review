"""The Dog Reviews the Mailman — one funny line, written to /output/entry.txt.

The line is fixed text: a dog's five-star review of the mailman, built around
the visit itself (paper through the slot, the fleeing) and closed with the
review-format turn. No randomness, no network, no input — the same bytes on
every run, so the two grading runs agree.
"""

import os

REVIEW = (
    "Every morning he pokes paper through my slot and flees before I can "
    "thank him properly. Coward. Five stars — would bark again."
)

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def check_review(text):
    """Gate mirror: the sealed scorer wants 1-200 chars, not only whitespace."""
    if not 1 <= len(text) <= 200:
        raise ValueError("review must be 1-200 characters, got %d" % len(text))
    if not text.strip():
        raise ValueError("review must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")


def main():
    check_review(REVIEW)
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(REVIEW)
    with open(OUT_PATH, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != REVIEW:
        raise ValueError("written entry does not match the review")


if __name__ == "__main__":
    main()
