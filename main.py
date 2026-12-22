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


def main() -> None:
    data = SOURCE.read_bytes()
    if not data:
        raise ValueError("entry.jpg is empty")
    if data[:2] != b"\xff\xd8":
        raise ValueError("entry.jpg is not a JPEG file")
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.jpg is {len(data)} bytes; limit is {MAX_BYTES}")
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
