"""The printer's excuse: boarding pass, 5:58, six months of warnings.

A specific machine with a specific grudge -- the empty-tray light
was ignored until panic became the only language left.
"""

import os

LINE = (
    "I ate your boarding pass at 5:58 because you ignored my "
    "empty-tray light for six months. Panic, apparently, is the "
    "only language you read."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
