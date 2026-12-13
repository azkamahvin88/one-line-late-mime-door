"""One-line excuse for being late.

Deterministic program/v1 entry: writes exactly one line to
/output/entry.txt (the grader's artifact), falling back to a local
entry.txt when /output is not available (plain local runs).
"""

from pathlib import Path

LINE = (
    "Sorry I'm late: a mime trapped me in an invisible box, "
    "and legally I had to wait for him to invent a door."
)


def write_entry() -> Path:
    """Write the single line, preferring the grader's /output path."""
    graded = Path("/output/entry.txt")
    try:
        graded.parent.mkdir(parents=True, exist_ok=True)
        graded.write_text(LINE, encoding="utf-8")
        return graded
    except OSError:
        local = Path("entry.txt")
        local.write_text(LINE, encoding="utf-8")
        return local


def main() -> None:
    # Gate self-check: one line, UTF-8, 1..200 characters, not blank.
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 200
    assert LINE.strip()
    target = write_entry()
    print(f"wrote {len(LINE)} characters to {target}")
    print(LINE)


if __name__ == "__main__":
    main()
