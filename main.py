"""Letter to Your Future Self: One Crypto Lesson.

Writes one short letter to /output/entry.txt (via MAKEFUN_OUTPUT_DIR).
Python 3.13, standard library only, deterministic.
"""

import os

LETTER = (
    "Dear future me,\n"
    "\n"
    "Remember the night you sold all 40 of your tokens at $1.12 because the "
    "chart turned red at 2 a.m.? You woke up to $1.87 and felt ashamed of "
    "the tired stranger who sold. The lesson wasn't patience \u2014 it was that you "
    "make your worst decisions tired, alone, and staring at a screen. Now you "
    "write the sell price down before you buy, and you never trade after "
    "midnight. Forgive him, and keep that promise. The money comes back. "
    "Trust in yourself is harder to earn twice.\n"
    "\n"
    "\u2014 Me"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LETTER)


if __name__ == "__main__":
    main()
