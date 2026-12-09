"""Print a cat's star-rated review of its human's life choices.

The verdict is written the way a cat would file it: a two-star rating,
then the evidence. First the partner who is allergic to the cat, then
the employer who would replace the human by Friday despite the late
hours. Against that record, the closing reversal -- the cat is somehow
the difficult one -- is the judgment the whole line has been building
toward, and it stops there.
"""

import os
from pathlib import Path

REVIEW = (
    "Two stars: allergic girlfriend, a boss who'd replace him by "
    "Friday, and somehow I'm the difficult one."
)


def emit() -> None:
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        target_dir.mkdir(parents=True, exist_ok=True)
        (target_dir / "entry.txt").write_text(REVIEW, encoding="utf-8")
    except OSError:
        pass
    print(REVIEW)


if __name__ == "__main__":
    emit()
