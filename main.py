"""The Friday Ship Lie-Off — one-line entry.

Writes a single line (<=140 chars) to /output/entry.txt: the most
convincing lie a developer tells themselves right before shipping
on a Friday.
"""

import os

ENTRY = "Deploying at 4:59 on a Friday because a bug nobody notices until Monday is basically a feature."


def main() -> None:
    # Gate mirror: the sealed scorer requires UTF-8 text of 1-140
    # characters, not only white space. Fail loudly here rather than
    # shipping an invalid entry.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry is only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
