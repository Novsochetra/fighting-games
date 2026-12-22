"""Where a cave of the Ravine opens to the air: the wall's end as the rock leaves it, blocks still up under the
lip, blocks come down before them, a gap bitten between, a root let down over it (`dress/ra-return.png`, laid
`'behind'` at the cavern's right end); and the cavern's near side, the ends of the ledge's courses standing out into
the dark where the candles catch them (`dress/ra-jamb.png`).
"""
import numpy as np
from PIL import Image

from sp_dress_kit import trimmed
from sp_layers_west_kit import image, rgba, strip, toned, turned
from sp_zone_ravine_planes import planed
from sp_zone_ravine_stones import ART, stone

# in the lip's shade, with the sky's blue on it
COOL = (196, 214, 226)
TALL = 49
EDGE = (26, 38, 50)
# rows gone from the top of each five columns
FALLEN = [3, 3, 4, 4, 5, 5, 7, 8, 8, 11, 13, 14, 17]
# (stone, x, foot row, turned, upside down, light): the farthest first
RETURN = [
    ('plank', 6, 47, False, False, 0.6), ('low', 0, 32, True, False, 0.62), ('hump', -4, 19, True, True, 0.62),
    ('nub', 24, 26, False, True, 0.7), ('crag', 14, 52, True, False, 0.78), ('chip', 4, 45, False, False, 0.86),
]
# the cavern's near side, column 0 on the ledge's end: its straw over the edge, then the ends of its own three courses,
# each as far out as it broke. s straw, y its lit tips, b its underside, l m n g a stone from its top to its foot,
# c what the candles catch, d the dark round it
JAMB = [
    'b......', 'ssy....', 'ssssy..', 'bssy...', 'bbs.s..', 'dbd.b..', 'dd.....', 'd......', 'mmd....', 'mmmd...',
    'mnmc...', 'nnmc...', 'nnmc...', 'nnmd...', 'ngd....', 'gd.....', 'd......', 'dd.....', 'lllld..', 'mmmmld.',
    'nmnmmc.', 'nnnnmc.', 'gnnngd.', 'dggdd..', 'ldd....', 'lll....', 'mnmc...', 'nnmc...', 'nnnd...', 'gggd...',
]
TONES = {
    's': (206, 142, 78), 'y': (234, 198, 122), 'b': (146, 92, 62), 'l': (156, 114, 82), 'm': (124, 86, 72),
    'n': (106, 76, 66), 'g': (72, 66, 68), 'c': (196, 134, 86), 'd': EDGE,
}


def block(name, over, hanging, seed):
    one = turned(stone(name)) if over else stone(name)

    return planed(one.transpose(Image.Transpose.FLIP_TOP_BOTTOM) if hanging else one, seed, arris=(0.7, 0.5))


def wall_return():
    stones = [
        (toned(block(name, over, hanging, i + 2), light, 0.8, COOL), x + 6, foot)
        for i, (name, x, foot, over, hanging, light) in enumerate(RETURN)
    ]
    values = rgba(strip(64, stones, height=TALL))
    root = rgba(toned(Image.open(ART / 'dress/wall-root-b.png').convert('RGBA'), 0.86, 0.8))
    part = values[2:2 + root.shape[0], 20:20 + root.shape[1]]
    shown = root[:part.shape[0]]
    part[shown[..., 3] > 0] = shown[shown[..., 3] > 0]
    # its top falls away from the lip stone by stone, its new edge as dark as the rest
    for x, top in enumerate(np.repeat(FALLEN, 5)[:values.shape[1]]):
        gone = values[top, x, 3] > 0
        values[:top, x] = 0
        values[top, x] = (*EDGE, 255) if gone else 0

    # what falls past the ground's own first row is under it
    values[-1, values[-1, :, 3] > 0, :3] = EDGE

    return trimmed(image(values))


def jamb():
    values = np.zeros((len(JAMB), len(JAMB[0]), 4), float)
    for y, row in enumerate(JAMB):
        for x, one in enumerate(row):
            if one != '.':
                values[y, x] = (*TONES[one], 255)

    return image(values)


def build():
    return {'ra-return': wall_return(), 'ra-jamb': jamb()}
