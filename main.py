"""A smoke detector files its restaurant review.

The detector watched dinner from the ceiling, sounded the alarm,
and still had to watch the result get plated with confidence.
This program writes that one-star verdict to /output/entry.txt.
"""

from pathlib import Path

REVIEW = (
    "One star: I screamed for six straight minutes and the chef still "
    "plated the blackened chicken as 'Cajun-style' - I'm the only "
    "honest critic in this kitchen."
)

LIMIT = 180


def check(line: str) -> None:
    """Guard the kit rules: one non-empty line, at most LIMIT chars."""
    assert line.strip(), "review must not be blank"
    assert "\n" not in line, "review must stay on a single line"
    assert len(line) <= LIMIT, f"review is {len(line)} chars, limit {LIMIT}"


def main() -> None:
    check(REVIEW)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(REVIEW + "\n", encoding="utf-8")
    print(REVIEW)
    print(f"characters: {len(REVIEW)}/{LIMIT}")


if __name__ == "__main__":
    main()
