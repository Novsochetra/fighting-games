"""Writes fx/bull-wet.png: the bull's legs again, every frame of his body's sheet, only as high as the water of a pool came up
them and dark with it. The game lays it over him where he wades. Run it after pk_boats_bull.py.
"""
import numpy as np
from PIL import Image

from pk_boats_lib import BOATS
from pk_fx_lib import FX

FRAME, TOP, ROWS = 196, 94, 20
WET = np.array((38, 58, 60), float)


def main():
    sheet = np.array(Image.open(BOATS / 'elephant.png').convert('RGBA'))[TOP:TOP + ROWS].astype(float)
    across = np.arange(sheet.shape[1])
    edge = np.round(3 + 1.6 * np.sin(across * 0.45) + 1.2 * np.sin(across * 0.17 + 1))
    rows = np.arange(ROWS)[:, None]
    wet = (sheet[..., 3] > 0) & (rows >= edge) & ~((rows == edge) & (across % 3 == 0))
    dark = np.round(sheet[..., :3] * 0.5 + WET * 0.26)
    gleam = wet & (rows == edge + 1) & (across % 7 < 2)
    dark[gleam] = sheet[..., :3][gleam]
    out = np.dstack([dark, wet * 255]).astype(np.uint8)
    out[~wet] = 0
    Image.fromarray(out, 'RGBA').save(FX / 'bull-wet.png', optimize=True)
    print('bull-wet', sheet.shape[1] // FRAME, 'frames of', FRAME, 'x', ROWS)


if __name__ == '__main__':
    main()
