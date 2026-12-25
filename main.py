"""3PM crisis, empty mug — write the one-line entry to ``entry.txt``.

This tiny program exists for a single purpose: emit one carefully counted
line of text for a make.fun bounty. The entry is kept in :data:`LINE` so it
can be reviewed (and length-checked) without running anything, and
:func:`main` validates it before writing so a stray newline or an
over-length edit fails loudly instead of producing an invalid submission.

Output goes to ``/output/entry.txt`` when that directory is writable (the
location the bounty runner expects). If ``/output`` is unavailable — for
example when running the script locally on a laptop — the program falls
back to ``./output/entry.txt`` relative to the current working directory.
"""

import sys
from pathlib import Path

LINE = "3PM crisis: my mug is empty, my brain has left the meeting, and only a refill can negotiate its return."
MAX_CHARS = 160
ENTRY_FILENAME = "entry.txt"

__all__ = ["LINE", "MAX_CHARS", "ENTRY_FILENAME", "main"]


def _validate(line: str = LINE, max_chars: int = MAX_CHARS) -> None:
    """Raise ``ValueError`` unless *line* is a single line within the limit.

    The bounty accepts exactly one line, so embedded carriage returns or
    newlines are rejected, as is an empty string or anything longer than
    *max_chars* characters. The error message reports the actual length to
    make fixing an over-length edit quick.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line (no newline characters)")
    if not 1 <= len(line) <= max_chars:
        raise ValueError(
            f"entry must be 1-{max_chars} characters, got {len(line)}"
        )


def _write_entry(output_dir: Path) -> Path:
    """Create *output_dir* if needed, write the entry there, return its path."""
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / ENTRY_FILENAME
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    return entry_path


def main() -> int:
    """Validate the entry and write it out; return a process exit code.

    Returns ``0`` on success and ``1`` if validation fails, so callers and
    shell scripts can tell a bad entry apart from a successful run.
    """
    try:
        _validate()
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    try:
        _write_entry(Path("/output"))
    except OSError:
        # /output is unavailable or not writable; fall back to ./output.
        _write_entry(Path.cwd() / "output")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
