"""Write the microwave's one-line excuse for cold food on a spinning plate.

The magnetron called in sick, so the microwave did the only part of its
job it could still do: spin. One line, under 280 characters, written to
/output/entry.txt. Runs in a sandbox with no network.
"""

import os

EXCUSE = (
    "I spun your plate for two full minutes and heated nothing because "
    "the magnetron called in sick, so I did the only part of my job I "
    "could still do: spin."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = EXCUSE.replace("\n", " ").strip()
    assert 1 <= len(line) <= 280, f"entry is {len(line)} characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
