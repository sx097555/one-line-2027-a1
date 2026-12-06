"""One line predicting 2027: Bitcoin, gold, or AI.

Writes the entry to /output/entry.txt (UTF-8, exactly one line).
"""

import os

ENTRY = (
    "By June 2027, an AI lawyer wins its first real trial \u2014 and "
    "400,000 junior associates discover their law degree was just a very "
    "expensive PDF."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
