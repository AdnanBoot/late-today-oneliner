#!/usr/bin/env python3
"""One Line: The Funniest Reason You Are Running Late Today.

Writes one funny one-line excuse for being late today to
/output/entry.txt. Stdlib only, deterministic, no network access,
no reads outside this repository.
"""

import os

LINE = (
    "My cat walked across my keyboard, cancelled my 9 a.m., "
    "and I respected the decision."
)


def main() -> None:
    # The gate accepts 1 to 200 characters of UTF-8 text; refuse to
    # write anything outside it rather than submit an invalid entry.
    if not 1 <= len(LINE) <= 200 or not LINE.strip():
        raise SystemExit("entry line outside the 1-200 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
