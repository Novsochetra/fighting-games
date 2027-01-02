"""The Floating Market's far lake after sunset, the boats half way to it, and its near water.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python ts_market_lake.py far
    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python ts_market_lake.py water <what stands behind, on a clear picture> <what floats>
"""
import sys

import numpy as np
from PIL import Image

from ts_art import MISSION, cleared, graded, raw_path
from ts_one_sheet import pixelized
from ts_water import Strip, Water, water

OUT = MISSION / 'art/market'
SHORE = 150
FAR_SCALE, FAR_SHORE, FAR_COLOURS = 3.6, 783, 28
# the painted sky is pink: a little more straw in it makes it coral, and paler than all that is near
CORAL = {'multiply': (1.02, 1.08, 0.9), 'saturation': 0.72, 'lift': 12}

MIDDLE, MIDDLE_SCALE, MIDDLE_WIDE = (12, 426, 1524, 594), 4, 600
# the empty place between two of its groups
GAP = 231
HAZE = {'multiply': (1.0, 1.04, 1.1), 'saturation': 0.5, 'lift': 34}

# rows of its mirror, by how much each lies to one side, and the colour of the lake it lies on
SEEN, LAKE = (0, 1, -1, 2, 0, -2, 1), (172, 148, 140)

NEAR_WATER = Water('market/water', {
    'water-back': Strip((840, 1032), 168, 216, (1.3, 1.3, 1.3), edge=22),
    'water-front': Strip((940, 1012), 198, 216, (0.84, 0.95, 1)),
}, deep=(46, 58, 64), glint=70, colours=20)


def far():
    painted = graded(Image.open(raw_path('market/far')), **CORAL)
    size = round(painted.width / FAR_SCALE), round(painted.height / FAR_SCALE)
    small, = pixelized('market-far', [(painted, size)], FAR_COLOURS)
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
    painted = graded(cleared(Image.open(raw_path('market/middle'))).crop(MIDDLE), **HAZE)
    size = round(painted.width / MIDDLE_SCALE), round(painted.height / MIDDLE_SCALE)
    small, = pixelized('market-middle', [(painted, size)], 16)
    wide = Image.new('RGBA', (MIDDLE_WIDE, small.height))
    wide.paste(small.crop((0, 0, GAP, small.height)), (0, 0))
    wide.paste(small.crop((GAP, 0, small.width, small.height)), (MIDDLE_WIDE - small.width + GAP - 70, 0))

    return afloat(wide)


if __name__ == '__main__':
    made = {'far': far(), 'middle': middle()} if sys.argv[1] == 'far' else water(NEAR_WATER, sys.argv[2:])
    for name, picture in made.items():
        picture.save(OUT / f'{name}.png', optimize=True)
        print(name, picture.size)
