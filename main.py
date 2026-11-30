#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy — Account A entry.

Writes a single one-line cat hotel review to /output/entry.txt.
Deterministic, self-contained, no network, no secrets.
"""
import os

ENTRY = (
    "One star: the blanket was 200-thread-count sandpaper and the treat "
    "servant took 40 minutes to answer the bell, so I slept on the "
    "manager's face."
)


def validate_entry(text: str) -> str:
    """Gate-check the entry and return it unchanged.

    Rules: UTF-8, 1-159 chars, not blank, exactly one line.
    Raises ValueError (not assert) so the gate still holds under
    `python -O`, where assert statements are stripped.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= 159:
        raise ValueError(f"length {len(text)} outside 1-159")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    text.encode("utf-8")
    return text


def main() -> None:
    text = validate_entry(ENTRY)

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)

    # Verify what was written.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise ValueError("written output differs from entry")
    print(f"Wrote {out_path} ({len(written)} characters)")


if __name__ == "__main__":
    main()
