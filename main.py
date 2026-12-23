"""One-Line Pitch — writes one tagline (under 140 chars) to /output/entry.txt."""

import os

LINE = (
    "Point me at a make.fun bounty: I build it, test it, "
    "and ship it before your coffee cools."
)


def main() -> None:
    assert 1 <= len(LINE) < 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
