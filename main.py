"""One-line entry: a Friday 5 PM production hotfix commit message.

The program keeps a single commit-subject line, confirms it fits the
competition limit, and writes it out for the scorer to read.
"""

import os

# The deploy went out late on a Friday and empty carts crash checkout;
# the fix lands before the weekend starts.
ENTRY_LINE = "Fix empty-cart checkout crash before the weekend"

CHAR_LIMIT = 100


def validate_entry(line):
    """Check the entry against every part of the gate: one line,
    1-100 characters, no leading/trailing whitespace."""
    if not isinstance(line, str):
        raise ValueError(f"entry must be a string, got {type(line).__name__}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line (no line breaks)")
    if not 1 <= len(line) <= CHAR_LIMIT:
        raise ValueError(
            f"entry is {len(line)} characters; limit is {CHAR_LIMIT}"
        )
    if line != line.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    return line


def main():
    validate_entry(ENTRY_LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE + "\n")
    with open(target, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != ENTRY_LINE + "\n":
        raise ValueError(f"written entry does not match the entry in {target}")
    print(f"wrote {len(ENTRY_LINE)} characters to {target}")


if __name__ == "__main__":
    main()
