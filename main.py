"""Cat's out-of-office entry writer. handwritten dec18"""
import os
from pathlib import Path

TEXT = 'Out of office: my human is on vacation and I am asleep on their keyboard. For emergencies, shake the treat bag. I will not reply.'
MAX_CHARS = 200


def gate_check(value, limit):
    """Reject empty, multiline, or over-limit entry text."""
    if not value.strip():
        raise ValueError("entry text must not be empty")
    if "\n" in value or "\r" in value:
        raise ValueError("entry must stay on one line")
    if len(value) > limit:
        raise ValueError(f"entry is {len(value)} chars, limit is {limit}")
    return value


def char_count():
    return len(TEXT)


def output_path():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main():
    checked = gate_check(TEXT, MAX_CHARS)
    output_path().write_text(checked + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
