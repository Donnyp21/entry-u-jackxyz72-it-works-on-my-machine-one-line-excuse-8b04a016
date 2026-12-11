"""One-line excuse for 'it works on my machine' — make.fun entry.

The line (120 chars, under the 160 cap) leans on specificity: a precise
time, a screaming fan, invented env vars, and conveniently no witnesses.
"""


def excuse() -> str:
    return (
        "It works on my machine — specifically at 2:47 a.m., with the fan "
        "screaming, three env vars I invented, and no witnesses."
    )


if __name__ == "__main__":
    print(excuse())
