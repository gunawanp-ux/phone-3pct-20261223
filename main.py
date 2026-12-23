"""One-line phone-at-3% comedy entry.

Writes exactly one sentence to /output/entry.txt when that directory is
available (the judging sandbox), otherwise to ./entry.txt locally.
"""
import os

LINE = (
    "At 3% I have just enough power left to watch you ignore 14 chargers "
    "and pick the one cable that only works at a haunted angle."
)


def main() -> None:
    assert len(LINE) <= 140, len(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
