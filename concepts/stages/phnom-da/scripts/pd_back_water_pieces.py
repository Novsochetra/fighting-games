"""The things the back layers of the fields, the canal and the village are made of, cut out of the
paintings at the size each is seen at. Rows and columns in `FIXES` and `GROUND` are the paintings'.
"""
import hashlib
from functools import lru_cache

import numpy as np
from PIL import Image

from pd_art import CACHE, painting, trimmed
from pd_back_water_kit import KEY, despeckled, mended, picture_of, things

RAW_WIDTH = 1568

# no ladders in this mission: each is taken off its house, and the beam behind it made whole
FIXES = {
    'village-houses-r2b': (
        ('copy', 1400, 517, 1452, 545, 1291, 517),
        ('erase', 1291, 545, 1342, 582),
        ('erase', 1058, 460, 1124, 582),
        ('copy', 998, 460, 1014, 582, 1074, 460),
    ),
    'village-houses-r2': (
        ('erase', 899, 504, 965, 577),
        ('copy', 1000, 486, 1065, 504, 899, 486),
        ('erase', 1345, 549, 1414, 577),
        ('copy', 1205, 534, 1262, 549, 1350, 534),
    ),
    'village-mid': (
        ('copy', 262, 446, 336, 470, 166, 446),
        ('erase', 166, 470, 238, 632),
        ('erase', 418, 588, 472, 632),
        ('erase', 400, 588, 410, 632),
        ('erase', 481, 588, 486, 632),
        ('erase', 1352, 462, 1478, 612),
    ),
    # the black floor that joins the front things
    'village-front': (
        ('erase', 838, 600, 888, 672),
        ('erase', 1246, 600, 1268, 672),
        ('erase', 1412, 596, 1436, 672),
    ),
    'village-near': (('erase', 1270, 452, 1370, 562),),
    'fields-mid': (('erase', 1036, 536, 1110, 632), ('copy', 900, 560, 974, 574, 1036, 560)),
    'fields-near-r2': (
        ('copy', 74, 541, 237, 568, 74, 569),
        ('copy', 74, 541, 237, 568, 74, 590),
        ('copy', 74, 480, 237, 496, 74, 506),
    ),
}

# the painted ground is cut off at this row
GROUND = {'village-mid': 631, 'fields-mid': 631}

# each painting's things, left to right
THINGS = {
    'fields-mid': ['palms', 'bamboo', 'rick', 'huts', 'raintree'],
    'fields-near': ['r1-watch', 'arecas', 'r1-cart', 'banana-c', 'r1-shrine', 'r1-fence'],
    'fields-near-r2': ['watch', 'palms-a', 'cart', 'banana-a', 'shrine-a', 'fence'],
    'fields-near-r2b': ['r2b-watch', 'palms-b', 'r2b-cart', 'banana-b', 'shrine-b', 'r2b-fence'],
    'village-mid': ['hut', 'tiled', 'granary', 'coconuts', 'tree'],
    'village-houses-r2b': ['thatch', 'red', 'gable'],
    'village-houses-r2': ['low-thatch', 'low-red', 'low-small'],
    'village-near': ['rack', 'mortar', 'jars', 'shed', 'altar', 'papaya'],
    'tower-mid': ['hill'],
    'fields-front': ['rice', 'reed', 'lotus-a', 'lotus-b', 'sheaf', 'grass'],
    'village-front': ['post', 'prow', 'round-jar', 'poles', 'cut-jar'],
}

LEAFY = {'palms', 'raintree', 'arecas', 'palms-a', 'palms-b', 'banana-a', 'banana-b', 'banana-c',
         'coconuts', 'papaya'}


@lru_cache(maxsize=None)
def split(name):
    """The painting's things apart, each still at the painting's own size on the flat backdrop."""
    source = np.asarray(Image.open(mended(name, FIXES.get(name, ()))).convert('RGB')).copy()
    if name in GROUND:
        source[GROUND[name]:] = KEY

    solid = (source != np.array(KEY)).any(-1)
    pixels = np.dstack([source, solid * 255]).astype(np.uint8)
    found = things(picture_of(pixels), smallest=6000, reach=24)
    if len(found) != len(THINGS[name]):
        raise ValueError(f'{name}: {len(found)} things, {len(THINGS[name])} names')

    return dict(zip(THINGS[name], found))


def raw_thing(name):
    """One thing's picture on its own, saved for Pixelize; the margin keeps the backdrop findable."""
    home = next(home for home, names in THINGS.items() if name in names)
    fixes = hashlib.md5(repr(FIXES.get(home, ())).encode()).hexdigest()[:6]
    out = CACHE / f'bw-thing-{name}-{fixes}.png'
    if not out.exists():
        piece = split(home)[name]
        ground = Image.new('RGBA', (piece.width + 32, piece.height + 32), (*KEY, 255))
        ground.alpha_composite(piece, (16, 16))
        ground.convert('RGB').save(out)

    return out


@lru_cache(maxsize=None)
def thing(name, across=None):
    """A thing about `across` game pixels wide; its light comes from the left, as the mission's."""
    path = raw_thing(name)
    wide = Image.open(path).width
    picture = trimmed(painting(str(path), round(across * wide / (wide - 32))))

    return despeckled(picture) if name in LEAFY else picture
