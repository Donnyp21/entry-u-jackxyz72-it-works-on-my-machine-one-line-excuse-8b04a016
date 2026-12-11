"""Write the one-line works-on-my-machine excuse entry."""

import os

LINE = (
    "— because my laptop was quietly running one uncommitted file "
    "from March, and it chose 9:04 a.m., mid-demo, with my boss "
    "watching, to resign."
)

assert 1 <= len(LINE) <= 200, len(LINE)
assert LINE.strip() == LINE and "\n" not in LINE and "\r" not in LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
