"""Mom Just Learned to Text: The One-Liner.

Writes one text message -- the kind a mom sends right after learning
to text -- to entry.txt in the output directory.
"""

import os
from pathlib import Path

LINE = (
    "Dad passed away— sorry, passed his driving test!! "
    "he's FINE. this send button is a menace. love mom"
)


def candidate_dirs():
    """Yield output directories in priority order."""
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        yield Path(env_dir)
    yield Path("/output")
    yield Path(__file__).resolve().parent / "output"


def validated_line():
    """Return LINE after checking the gate: 1-120 characters, one line."""
    if not 1 <= len(LINE) <= 120:
        raise ValueError(f"line must be 1-120 chars, got {len(LINE)}")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must not contain a newline")
    return LINE


def try_write(directory, payload):
    """Create directory if needed and write payload as raw UTF-8 bytes.

    Writing bytes (rather than text mode) guarantees the same bytes on
    every platform -- no newline translation, no locale encoding.
    """
    directory.mkdir(parents=True, exist_ok=True)
    if not directory.is_dir():
        raise NotADirectoryError(f"output path is not a directory: {directory}")
    (directory / "entry.txt").write_bytes(payload)


def main():
    payload = (validated_line() + "\n").encode("utf-8")
    last_error = None
    seen = set()
    for directory in candidate_dirs():
        # Skip duplicates (e.g. MAKEFUN_OUTPUT_DIR already equals /output)
        # so a failing directory is not retried pointlessly.
        key = str(directory)
        if key in seen:
            continue
        seen.add(key)
        try:
            try_write(directory, payload)
            return
        except OSError as error:
            last_error = error
    raise last_error


if __name__ == "__main__":
    main()
