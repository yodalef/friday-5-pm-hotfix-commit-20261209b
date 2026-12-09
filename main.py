"""One-line entry: a Friday 5 PM production hotfix commit message.

The program keeps a single commit-subject line, confirms it fits the
competition limit, and writes it out for the scorer to read.
"""

import os

# The deploy went out late on a Friday and empty carts crash checkout;
# the fix lands before the weekend starts.
ENTRY_LINE = "Fix empty-cart checkout crash before the weekend"

CHAR_LIMIT = 100


def main():
    if not 1 <= len(ENTRY_LINE) <= CHAR_LIMIT:
        raise ValueError(
            f"entry is {len(ENTRY_LINE)} characters; limit is {CHAR_LIMIT}"
        )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE + "\n")
    print(f"wrote {len(ENTRY_LINE)} characters to {target}")


if __name__ == "__main__":
    main()
