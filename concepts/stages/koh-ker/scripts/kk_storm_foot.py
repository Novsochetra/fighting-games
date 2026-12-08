"""The storm sky plate's lowest 60 rows were lifted 15 % toward a pale gold so fighters read on
them; the lift began on one row (156), which left a pale straight band across the sky and the
rain curtain. This takes that lift out and lays it back as a slope from nothing at row 112 to
full at row 172, so there is no line. Reads the game's `back-storm.png`, writes
`out/sheets/back-storm.png` (same size).
"""
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
PLATE = HERE.parents[3] / 'apps/web/games/steel-and-dust/assets/backdrops/koh-ker/back-storm.png'
OUT = HERE.parent / 'out/sheets/back-storm.png'
PALE = np.array([0xe8, 0xe4, 0xc0], dtype=float)
LIFT, FROM_ROW = 0.15, 156
SLOPE = (112, 172)


def main():
    plate = np.asarray(Image.open(PLATE).convert('RGB')).astype(float)
    plain = plate.copy()
    plain[FROM_ROW:] = (plate[FROM_ROW:] - LIFT * PALE) / (1 - LIFT)
    rows = np.arange(plate.shape[0])
    share = np.clip((rows - SLOPE[0]) / (SLOPE[1] - SLOPE[0]), 0, 1)
    weight = (share * share * (3 - 2 * share) * LIFT)[:, None, None]
    out = plain + (PALE - plain) * weight
    Image.fromarray(np.clip(np.rint(out), 0, 255).astype(np.uint8), 'RGB').save(OUT)
    print(OUT.name, plate.shape)


if __name__ == '__main__':
    main()
