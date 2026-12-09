"""Write the cat's one-line review to /output/entry.txt."""

import os

LINE = (
    "Two stars: I've watched them trade daylight for rent, affection for "
    "approval, and every warm afternoon for a screen; not failing, just "
    "badly house-trained."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
