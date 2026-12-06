"""Entry for make.fun bounty: What You'd Do With Your Last $100.

Writes the single champion line to /output/entry.txt (the file the judge
reads) and prints it. Deterministic: no input, no randomness, no network.
Parent revision: docstring clarified, output byte-identical.
"""
import os

LINE = (
    "I'd repay my brother Daniel the $100 I borrowed in March for rent and "
    "told him it was for car repairs, because he never chased me, and I'm "
    "tired of being the brother who needed a lie to ask for help."
)


def main():
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
