"""The inside of the Wreck's hull, far off in the mist, and its near water.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python ts_wreck_lake.py far
    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python ts_wreck_lake.py water <what stands behind, on a clear picture> <what floats>
"""
import sys

from PIL import Image

from ts_art import MISSION, graded, raw_path
from ts_one_sheet import pixelized
from ts_water import Strip, Water, water

OUT = MISSION / 'art/wreck'
SHORE = 170
FAR_SCALE, FAR_SHORE, FAR_COLOURS = 4.6, 828, 28
# deeper and less green than painted: the pale plates of the path must stand out from it, and a black hero too
MIST = {'multiply': (0.6, 0.74, 0.77), 'saturation': 0.7, 'lift': 22}
# a little wider than true, so that one screen never shows the same rib twice
WIDE = 384

NEAR_WATER = Water('wreck/far', {
    'water-back': Strip((834, 1020), 184, 216, (0.95, 1, 1), edge=10),
    'water-front': Strip((850, 1000), 198, 216, (0.6, 0.7, 0.72)),
}, deep=(28, 52, 52), glint=300, colours=20, sunk=0.5)


def far():
    painted = graded(Image.open(raw_path('wreck/far')), **MIST)
    size = WIDE, round(painted.height / FAR_SCALE)
    small, = pixelized('wreck-far', [(painted, size)], FAR_COLOURS)
    top = round(FAR_SHORE / FAR_SCALE) - SHORE

    return small.crop((0, top, small.width, min(small.height, top + 216)))


if __name__ == '__main__':
    made = {'far': far()} if sys.argv[1] == 'far' else water(NEAR_WATER, sys.argv[2:])
    for name, picture in made.items():
        picture.save(OUT / f'{name}.png', optimize=True)
        print(name, picture.size)
