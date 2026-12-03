"""Adulthood, Reviewed in One Sentence.

Writes the competition entry: one sentence, at most 25 words, in the
voice of a product review of being an adult. The sentence is assembled
from three locked clauses so the review reads as a single complaint:

  verdict  -- the store-review energy ("Would not recommend")
  trial    -- childhood as the free trial that ends at eighteen
  price    -- the subscription that only gets more expensive

The gate allows 1-160 UTF-8 characters on a single line; this entry is
110 characters and 18 words. The output file ends with one newline.
"""

import hashlib
import os
import sys
from dataclasses import dataclass


# Competition gate (competition.yaml): entry.txt is UTF-8 text of
# 1-160 characters, a single line, at most 25 words.
MAX_CHARS = 160
MAX_WORDS = 25


@dataclass(frozen=True)
class Review:
    """The three clauses of the locked review sentence."""

    verdict: str
    trial: str
    price: str

    def render(self) -> str:
        return f"{self.verdict}: {self.trial} and {self.price}."


FINAL_REVIEW = Review(
    verdict="Would not recommend",
    trial="the free trial ends at eighteen",
    price="the subscription only gets more expensive every year",
)


# sha256 of the exact bytes entry.txt must contain (sentence + "\n").
# Any drift in the locked sentence fails loudly instead of shipping.
EXPECTED_SHA256 = "c6d7f0cdfc25b9e4fb330bb8f613a1cfefe11bcc5718b7ae04769a271b6843e7"


def validate(text: str) -> None:
    """Enforce the competition gate before anything is written."""
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text.encode("utf-8")) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows 1-{MAX_CHARS}")
    if len(text.split()) > MAX_WORDS:
        raise ValueError(f"entry exceeds the {MAX_WORDS}-word limit")


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = FINAL_REVIEW.render()
    validate(text)
    path = os.path.join(out_dir, "entry.txt")
    payload = (text + "\n").encode("utf-8")
    if hashlib.sha256(payload).hexdigest() != EXPECTED_SHA256:
        raise ValueError("rendered entry drifted from the locked sentence")
    with open(path, "wb") as f:
        f.write(payload)
    return 0


if __name__ == "__main__":
    sys.exit(main())
