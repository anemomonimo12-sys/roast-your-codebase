"""One-line roast of a messy codebase.

Writes exactly one brutally honest, funny line to /output/entry.txt.
Stdlib only, no network, no reading anything outside the repo.
"""

from pathlib import Path

ROAST = (
    "Your README swears it's clean architecture, but utils.py is a "
    "4,000-line god file where TODOs from 2019 go to retire."
)

MAX_LINE_CHARS = 180


def build_roast() -> str:
    """Return the one-line roast, validated against the competition gate.

    The line must be a single non-blank line of 1-180 characters, encoded
    as valid UTF-8. Any violation is a bug in the entry, so raise loudly
    instead of writing an entry that would fail the gate.
    """
    line = ROAST.strip()
    if not line:
        raise ValueError("roast line is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("roast line must be a single line")
    if len(line) > MAX_LINE_CHARS:
        raise ValueError(
            f"roast line is {len(line)} chars, over the {MAX_LINE_CHARS} limit"
        )
    line.encode("utf-8")  # raises UnicodeEncodeError if not valid UTF-8
    return line


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(build_roast(), encoding="utf-8")


if __name__ == "__main__":
    main()
