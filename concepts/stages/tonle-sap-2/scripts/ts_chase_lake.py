"""The Boat Chase's far lake in the last light, the trees half way to it, and its near water.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python ts_chase_lake.py far
    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python ts_chase_lake.py water <what stands behind, on a clear picture> <what floats>
"""
import sys

import numpy as np
from PIL import Image

from ts_art import MISSION, cleared, graded, raw_path
from ts_one_sheet import pixelized
from ts_water import Strip, Water, water

OUT = MISSION / 'art/chase'
SHORE = 150
FAR_SCALE, FAR_SHORE, FAR_COLOURS = 3.6, 812, 30
# the painted evening is a little dark and loud for a far side: paler, so the black hero stands out on it
DUSK = {'multiply': (1.06, 1.06, 1), 'saturation': 0.8, 'lift': 22}

MIDDLE, MIDDLE_SCALE, MIDDLE_WIDE = (16, 422, 1520, 580), 4, 600
# the empty place between two of its groups
GAP = 197
# its trees were painted violet
HAZE = {'multiply': (0.84, 1.04, 0.92), 'saturation': 0.7, 'lift': 18}

# rows of its mirror, by how much each lies to one side, and the colour of the lake it lies on
SEEN, LAKE = (0, 1, -1, 2, 0, -2, 1), (98, 128, 130)

NEAR_WATER = Water('chase/far', {
    'water-back': Strip((830, 1018), 172, 216, (0.92, 0.95, 0.95), edge=18),
    'water-front': Strip((880, 1000), 198, 216, (0.66, 0.74, 0.76)),
}, deep=(36, 62, 66), glint=20, colours=22, sunk=0.45)


def far():
    painted = graded(Image.open(raw_path('chase/far')), **DUSK)
    size = round(painted.width / FAR_SCALE), round(painted.height / FAR_SCALE)
    small, = pixelized('chase-far', [(painted, size)], FAR_COLOURS)
    top = round(FAR_SHORE / FAR_SCALE) - SHORE

    return small.crop((0, top, small.width, min(small.height, top + 216)))


def afloat(things):
    """what floats far off is seen in the lake too: a few broken rows, each a little to one side"""
    pixels = np.asarray(things)
    out = np.zeros((pixels.shape[0] + len(SEEN), *pixels.shape[1:]), np.uint8)
    out[: len(pixels)] = pixels
    for row, aside in enumerate(SEEN):
        line = np.roll(pixels[-2 - row * 2], aside, 0).copy()
        line[np.sin(np.arange(len(line)) / 3.1 + row * 2.3) < row / len(SEEN) * 1.6 - 1] = 0
        line[:, :3] = line[:, :3] * 0.45 + np.array(LAKE) * 0.55
        out[len(pixels) + row] = line

    return Image.fromarray(out)


def middle():
    """wider than the screen, so no boat comes twice in one view"""
    painted = graded(cleared(Image.open(raw_path('chase/middle'))).crop(MIDDLE), **HAZE)
    size = round(painted.width / MIDDLE_SCALE), round(painted.height / MIDDLE_SCALE)
    small, = pixelized('chase-middle', [(painted, size)], 16)
    wide = Image.new('RGBA', (MIDDLE_WIDE, small.height))
    wide.paste(small.crop((0, 0, GAP, small.height)), (0, 0))
    wide.paste(small.crop((GAP, 0, small.width, small.height)), (MIDDLE_WIDE - small.width + GAP - 70, 0))

    return afloat(wide)


if __name__ == '__main__':
    made = {'far': far(), 'middle': middle()} if sys.argv[1] == 'far' else water(NEAR_WATER, sys.argv[2:])
    for name, picture in made.items():
        picture.save(OUT / f'{name}.png', optimize=True)
        print(name, picture.size)
