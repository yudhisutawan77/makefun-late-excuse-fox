"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting to the
entry output file. The entry text is exactly one sentence, 120
characters, well inside the 199-character cap.
"""

import os
import sys
from pathlib import Path

ENTRY_TEXT = (
    "Sorry I'm late \u2014 a goose stole my badge at the station and I "
    "spent twenty minutes negotiating its return in breadcrumbs."
)


def pick_output_path() -> Path:
    """Pick where the entry text goes.

    Priority: ENTRY_OUT (a file, or a directory holding entry.txt),
    then MAKEFUN_OUTPUT_DIR, then /output/entry.txt, and only as a
    last resort a file named entry.txt in the current directory.
    """
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        target = Path(entry_out)
        if target.is_dir():
            return target / "entry.txt"
        return target

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"

    return Path("/output/entry.txt")


def emit_entry(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_TEXT, encoding="utf-8")


def main() -> int:
    path = pick_output_path()
    try:
        emit_entry(path)
    except OSError:
        # Last resort: a file named entry.txt in the current directory.
        fallback = Path.cwd() / "entry.txt"
        if fallback.resolve() != path.resolve():
            emit_entry(fallback)
        else:
            raise
    return 0


if __name__ == "__main__":
    sys.exit(main())
