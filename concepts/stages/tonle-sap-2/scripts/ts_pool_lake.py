"""The storm over the Crash Pool, what stands half way to it, and the near water.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python ts_pool_lake.py far
    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python ts_pool_lake.py water <what stands behind, on a clear picture> <what floats>
"""
import sys

from PIL import Image

from ts_art import MISSION, graded, raw_path
from ts_cut import less_shine
from ts_endless import going_right
from ts_one_sheet import pixelized
from ts_water import Strip, Water, water

OUT = MISSION / 'art/pool'
SHORE = 170
# the two ends lie over each other, so less of it is left: at this scale it is still one screen wide
FAR_SCALE, FAR_SHORE, FAR_COLOURS = 3.5, 812, 24
# the fin and the tear in the clouds were painted so pale that they came forward
PALEST = 158
STORM = {'multiply': (1, 1, 1), 'saturation': 0.9}

NEAR_WATER = Water('pool/far', {
    'water-back': Strip((780, 1000), 184, 216, (0.85, 0.92, 0.95), edge=10),
    'water-front': Strip((800, 1000), 198, 216, (0.58, 0.68, 0.72)),
}, deep=(34, 48, 56), glint=330, colours=20, sunk=0.5)


def far():
    painted = going_right(Image.open(raw_path('pool/far')).convert('RGB'))
    painted = graded(less_shine(painted, (0, 0, *painted.size), PALEST), **STORM)
    size = round(painted.width / FAR_SCALE), round(painted.height / FAR_SCALE)
    small, = pixelized('pool-far', [(painted, size)], FAR_COLOURS)
    top = round(FAR_SHORE / FAR_SCALE) - SHORE

    return small.crop((0, top, small.width, min(small.height, top + 216)))


if __name__ == '__main__':
    OUT.mkdir(parents=True, exist_ok=True)
    made = {'far': far()} if sys.argv[1] == 'far' else water(NEAR_WATER, sys.argv[2:])
    for name, picture in made.items():
        picture.save(OUT / f'{name}.png', optimize=True)
        print(name, picture.size)
