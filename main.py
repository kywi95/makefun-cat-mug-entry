"""Write the entry image for the cat-and-mug bounty.

The bounty asks for one square 1024x1024 PNG/JPEG image (at most 1 MiB)
showing a cat that clearly did not knock over that mug, written by the
program to /output/entry.png. The original artwork ships beside this
file as entry.jpg; this program copies it to the required output path.
"""

import shutil
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.jpg"
MAX_BYTES = 1024 * 1024


def validate_jpeg(data: bytes) -> None:
    """Raise ValueError unless *data* looks like a non-empty JPEG under the limit.

    Checks only the start-of-image marker and total size; it deliberately
    does not decode or re-encode the artwork, so the shipped image bytes
    reach the output path unchanged.
    """
    if not data:
        raise ValueError("entry.jpg is empty")
    if data[:2] != b"\xff\xd8" or data[-2:] != b"\xff\xd9":
        raise ValueError("entry.jpg is not a complete JPEG file")
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.jpg is {len(data)} bytes; limit is {MAX_BYTES}")


def main() -> None:
    """Validate entry.jpg and copy it to /output/entry.png.

    Falls back to a local ``output/`` directory next to this file when
    ``/output`` is not writable (for example, when run outside the
    bounty sandbox for a local smoke test).
    """
    if not SOURCE.is_file():
        raise FileNotFoundError(f"missing artwork file: {SOURCE}")
    data = SOURCE.read_bytes()
    validate_jpeg(data)
    try:
        target = Path("/output/entry.png")
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(SOURCE, target)
    except OSError:
        target = Path(__file__).resolve().parent / "output" / "entry.png"
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(SOURCE, target)
    print(f"Wrote {len(data)} bytes to {target}")


if __name__ == "__main__":
    main()
