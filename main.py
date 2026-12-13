"""Write one deadpan excuse for being late to /output/entry.txt.

Pure standard library, deterministic, no network. The line is a single
scene with one twist: the speaker joined the wrong wedding procession
and was 47 photos deep before the bride's mother asked which side he
was on.
"""

import os

ENTRY = (
    "I joined the wrong wedding procession and was 47 photos deep "
    "before the bride's mother asked which side I was on."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
