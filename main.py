"""Write the single entry image to /output/entry.png.

The picture shows a grandpa fast asleep in his favorite armchair, party
hat slipped sideways and Zzz drifting up, while his whole family is
frozen mid-surprise around him: cake with lit candles, balloons, gifts,
confetti in the air, fingers pressed to lips so nobody wakes him, and
the family dog in a tiny party hat holding a balloon string.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as handle:
        header = handle.read(8)
    if header != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    if os.path.getsize(source) > 1024 * 1024:
        raise ValueError("entry.png is larger than 1 MiB")
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
