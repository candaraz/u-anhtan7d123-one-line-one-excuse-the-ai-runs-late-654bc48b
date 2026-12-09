"""Build-ahead entry: an assistant explains its late arrival.

The program emits exactly one excuse line for the judge.
"""

import os

LATE_LINE = (
    "Sorry I'm late \u2014 six alarms fired, I summarized them "
    "into one, then snoozed the summary twice."
)


def write_entry() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LATE_LINE)


if __name__ == "__main__":
    write_entry()
