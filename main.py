"""Best Excuse Wins — writes one killer excuse for missing a deadline.

The program is deterministic: it always writes the same single sentence
to /output/entry.txt, so both grading runs produce byte-identical output.

Gate: the file must be UTF-8 text of 1 to 140 characters, not only
whitespace. The line below is one sentence, well inside that range, and
is written with no trailing newline so the file holds exactly the line.
"""

import os

EXCUSE = "My toddler hid my laptop in the laundry basket, and I only found it after the spin cycle."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(EXCUSE)


if __name__ == "__main__":
    main()
