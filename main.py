"""Quantum One-Liner Sprint — entry program.

Writes exactly one funny line about Schrodinger's cat to /output/entry.txt.
The line is a fixed, authored joke (no randomness, no network, no external
input): the humour lives in the line itself, and the program's job is only
to deliver it, verbatim, inside the 280-character gate. The line is 107
characters (110 bytes UTF-8), verified by running this program locally.
"""

import os

LINE = (
    "Schrödinger's cat is fine. It's the box that's in therapy "
    "— it has to hold two realities and a litter tray."
)


def main() -> None:
    # Gate check, same rule the sealed scorer applies: 1-280 chars, not
    # only whitespace. Fail loudly here rather than shipping an invalid line.
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars, outside 1-280"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
