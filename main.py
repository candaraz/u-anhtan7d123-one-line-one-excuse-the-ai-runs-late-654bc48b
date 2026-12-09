"""One Line, One Excuse: The AI Runs Late.

Writes the single-line excuse to /output/entry.txt.
"""

from pathlib import Path

EXCUSE = (
    "Sorry I'm late \u2014 I generated 14 excuses, ranked them "
    "by believability, and you're hearing number nine."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
