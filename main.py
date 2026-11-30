"""Entry for make.fun: Funniest Robot Vacuum Dating Bio.

Writes one line (at most 160 characters): the funniest dating-app bio
a robot vacuum cleaner would write about itself, to /output/entry.txt.
Python 3, standard library only, no network.
"""

import os

LINE = "I patrol your floors nightly, bump into everything, and still come home to charge. Looking for someone who won't unplug me mid-date."


def main() -> None:
    assert 1 <= len(LINE) <= 160, "the line must be 1 to 160 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
