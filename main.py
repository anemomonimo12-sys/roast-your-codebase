"""One-line roast of a messy codebase.

Writes exactly one brutally honest, funny line to /output/entry.txt.
Stdlib only, no network, no reading anything outside the repo.
"""

from pathlib import Path

ROAST = (
    "Your README swears it's clean architecture, but utils.py is a "
    "4,000-line god file where TODOs from 2019 go to retire."
)


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ROAST, encoding="utf-8")


if __name__ == "__main__":
    main()
