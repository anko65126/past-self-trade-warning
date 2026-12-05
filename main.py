"""One Line to Your Past Self Before That Trade.

Writes one line (under 280 characters) to /output/entry.txt: the
warning to my past self at 3:12 a.m., seconds before buying 40 SOL
at $261 with the rent money. First-person deadpan, concrete
numbers, and the meaning flips in the last clause. Deterministic,
standard library only, no network.
"""

import os

LINE = (
    "Don't buy 40 SOL at $261 with the rent money at 3:12 a.m. "
    "— in eleven minutes it is $238, the stop-loss you swore you "
    "set never existed, and the landlord does not accept "
    "unrealized gains."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
