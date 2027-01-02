"""The Drowned Forest's far trees in the mist, and its near water.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python ts_forest_lake.py far
    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python ts_forest_lake.py water <what stands behind, on a clear picture> <what floats>
"""
import sys

import numpy as np
from PIL import Image

from ts_art import MISSION, graded, raw_path
from ts_one_sheet import pixelized
from ts_water import Strip, Water, water

OUT = MISSION / 'art/forest'
SHORE = 150
FAR_SCALE, FAR_SHORE, FAR_COLOURS = 3.6, 826, 28
# paler than painted: a black hero and dark ground stand before it
MIST = {'multiply': (1.08, 1.1, 1.08), 'saturation': 0.72, 'lift': 26}

NEAR_WATER = Water('forest/far', {
    'water-back': Strip((834, 1020), 172, 216, (0.95, 1, 1), edge=18),
    'water-front': Strip((850, 1000), 198, 216, (0.6, 0.7, 0.72)),
}, deep=(28, 52, 52), glint=300, colours=20, sunk=0.5)

# the far trunks lie in the water under the shore, pressed flat, weaker with each row
MIRROR_ROWS, PRESSED, MIRRORED, GLINT = 34, 1.7, 0.6, 14
RIPPLE = (0, 0, 1, 1, 0, -1)


def nearest(rgb, palette):
    return palette[((rgb[:, None] - palette[None]) ** 2).sum(-1).argmin(-1)]


def with_mirror(small):
    pixels = np.asarray(small.convert('RGB')).astype(float)
    palette = np.unique(pixels.reshape(-1, 3), axis=0)
    water = np.median(pixels[SHORE + 4], axis=0)
    out = pixels.copy()
    for row in range(1, MIRROR_ROWS):
        trees = np.roll(pixels[round(SHORE - 2 - row * PRESSED)], RIPPLE[row % len(RIPPLE)], 0)
        part = MIRRORED * (1 - row / MIRROR_ROWS)
        line = pixels[SHORE + row]
        plain = line.sum(-1) < water.sum() + GLINT
        out[SHORE + row, plain] = nearest(line * (1 - part) + (trees - 26) * part, palette)[plain]

    return Image.fromarray(out.astype(np.uint8))


def far():
    painted = graded(Image.open(raw_path('forest/far')), **MIST)
    size = round(painted.width / FAR_SCALE), round(painted.height / FAR_SCALE)
    small, = pixelized('forest-far', [(painted, size)], FAR_COLOURS)
    top = round(FAR_SHORE / FAR_SCALE) - SHORE

    return with_mirror(small.crop((0, top, small.width, min(small.height, top + 216))))


if __name__ == '__main__':
    made = {'far': far()} if sys.argv[1] == 'far' else water(NEAR_WATER, sys.argv[2:])
    for name, picture in made.items():
        picture.save(OUT / f'{name}.png', optimize=True)
        print(name, picture.size)
