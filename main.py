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


def main():
    payload = (LINE + "\n").encode("utf-8")
    last_error = None
    for directory in candidate_dirs():
        try:
            directory.mkdir(parents=True, exist_ok=True)
            (directory / "entry.txt").write_bytes(payload)
            return
        except OSError as error:
            last_error = error
    raise last_error


if __name__ == "__main__":
    main()
