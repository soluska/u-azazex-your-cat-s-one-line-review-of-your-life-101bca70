"""Write the cat's one-line review to /output/entry.txt.

The line is built as a tiny review: a two-star verdict up front, then
three parallel trades the cat has watched its human make (daylight,
affection, and warm afternoons, each swapped for something colder),
and finally a verdict that softens the judgment -- the human is not
failing at life, merely badly house-trained, which is exactly the
kind of flaw a cat would notice and grade.
"""

import os

# The three pieces mirror the review's structure: verdict, the trades
# the cat has observed, and the closing judgment. Concatenated, they
# form the single 155-character line written to the output file.
_VERDICT = "Two stars: I've watched them trade "
_TRADES = (
    "daylight for rent, affection for approval, "
    "and every warm afternoon for a screen; "
)
_JUDGMENT = "not failing, just badly house-trained."

LINE = _VERDICT + _TRADES + _JUDGMENT


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
