"""Write one deadpan excuse for being late to /output/entry.txt.

Pure standard library, deterministic, no network. The line is a single
scene with one twist: the speaker joined the wrong wedding procession
and was 47 photos deep before the bride's mother asked which side he
was on.
"""

from pathlib import Path

ENTRY_TEXT = (
    "I joined the wrong wedding procession and was 47 photos deep "
    "before the bride's mother asked which side I was on."
)
OUTPUT_PATH = Path("/output/entry.txt")


def validate_entry(text: str) -> str:
    """Return text unchanged only if it is one line of 1-200 characters."""
    if not 1 <= len(text) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main() -> None:
    entry = validate_entry(ENTRY_TEXT)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry, encoding="utf-8")


if __name__ == "__main__":
    main()
