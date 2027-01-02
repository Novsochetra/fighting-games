"""The Stilt Village's far lake, and its near water with what stands in it seen upside down, dark and pressed flat.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python ts_village_lake.py far
    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python ts_village_lake.py water <what stands behind, on a clear picture> <what floats>
"""
import sys

from PIL import Image

from ts_art import MISSION, cleared, graded, raw_path
from ts_one_sheet import pixelized
from ts_water import Strip, Water, water

OUT = MISSION / 'art/village'
# the lake's far shore stands on this row of the screen
SHORE = 150
FAR_SCALE, FAR_SHORE = 3.6, 794
# the far side is paler and softer than all that is near
PALE = {'multiply': (0.98, 1, 1.02), 'saturation': 0.84, 'lift': 8}
FAR_COLOURS = 30

MIDDLE, MIDDLE_SCALE, MIDDLE_WIDE = (20, 408, 1516, 606), 4, 560
# the empty place between two of its groups
GAP = 236
# its far nets were painted pink, and are loose dots once small
NETS = (948, 408, 1212, 606)
HAZE = {'multiply': (0.84, 0.96, 0.92), 'saturation': 0.8}

# the near water is two strips: one behind the boats, one over their bottoms. The nearer, the darker
NEAR_WATER = Water('village/far-a', {
    'water-back': Strip((640, 930), 183, 216, (0.7, 0.83, 0.8)),
    'water-front': Strip((860, 1010), 198, 216, (0.46, 0.64, 0.64)),
}, deep=(48, 80, 74))


def far():
    painted = graded(Image.open(raw_path('village/far-b')), **PALE)
    size = round(painted.width / FAR_SCALE), round(painted.height / FAR_SCALE)
    small, = pixelized('village-far', [(painted, size)], FAR_COLOURS)
    top = round(FAR_SHORE / FAR_SCALE) - SHORE

    return small.crop((0, top, small.width, min(small.height, top + 216)))


def middle():
    """the houses half way to the far shore; wider than the screen, so no house comes twice in one view"""
    whole = cleared(Image.open(raw_path('village/middle')))
    whole.paste((0, 0, 0, 0), NETS)
    painted = graded(whole.crop(MIDDLE), **HAZE)
    size = round(painted.width / MIDDLE_SCALE), round(painted.height / MIDDLE_SCALE)
    small, = pixelized('village-middle', [(painted, size)], 16)
    wide = Image.new('RGBA', (MIDDLE_WIDE, small.height))
    wide.paste(small.crop((0, 0, GAP, small.height)), (0, 0))
    wide.paste(small.crop((GAP, 0, small.width, small.height)), (MIDDLE_WIDE - small.width + GAP - 60, 0))

    return wide


if __name__ == '__main__':
    made = {'far': far(), 'middle': middle()} if sys.argv[1] == 'far' else water(NEAR_WATER, sys.argv[2:])
    for name, picture in made.items():
        picture.save(OUT / f'{name}.png', optimize=True)
        print(name, picture.size)
