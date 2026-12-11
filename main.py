"""Write the one-line works-on-my-machine excuse entry."""

import os

LINE = (
    "\u2014 because my laptop has one uncommitted file from March doing "
    "all the work, and it chose 9:04 a.m., mid-demo, with my boss "
    "watching, to finally tell you."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
