"""Emit a cat's one-line review of its human's life choices.

Review-format verdict in the cat's own voice: a star rating, then two of
the human's choices judged by feline priorities -- a partner allergic to
the cat, and late hours for an employer who would replace him within the
week. The turn lands on the cat being called the difficult one, which
reverses who has actually been making the unreasonable choices.
"""

import os
from pathlib import Path

LINE = (
    "Two stars: an allergic girlfriend, a boss who'd replace him by "
    "Friday, and somehow I'm the difficult one."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    except OSError:
        # Stdout still carries the line if the output folder is unwritable.
        pass
    print(LINE)


if __name__ == "__main__":
    main()
