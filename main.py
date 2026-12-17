# SPDX-License-Identifier: MIT
"""Write one very polite apology for a very large mistake."""

from pathlib import Path

MESSAGE = (
    "Please accept my deepest apology and a deep bow: I accidentally "
    "deleted production, the fault is wholly mine, and I will stay to "
    "help restore every row — and bring cake."
)


def main() -> None:
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(MESSAGE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(MESSAGE + "\n", encoding="utf-8")
    print(MESSAGE)


if __name__ == "__main__":
    main()
