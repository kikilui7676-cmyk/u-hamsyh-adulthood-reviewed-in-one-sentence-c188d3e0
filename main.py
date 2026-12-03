"""Write the competition entry to $MAKEFUN_OUTPUT_DIR/entry.txt.

Entry: one sentence, at most 25 words, in the voice of a product review
of being an adult. Chosen by a 24-candidate pairwise elimination
tournament: the free-trial/subscription line won because its punch sits
in the first clause, it names one concrete adult truth (rising cost),
and it keeps the would-not-recommend review voice throughout.
"""

import os
from pathlib import Path

ENTRY = "Would not recommend: the free trial ends at eighteen and the subscription only gets more expensive every year."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
