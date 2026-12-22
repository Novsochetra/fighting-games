"""Where the Ravine's straw and stone stop (`dress/ra-*.png`), so nothing ends on a ruled line:

    ra-hem-r-a, -b   the straw of a deck or a step drooping over its right end, -l- over its left: set at the
                     end's own column, the deck's walk line is its row 2
    ra-crest-cave    the bare broken top of the wall behind the way up out of the store cave
    ra-crest-arch    what the arch's far pier has shed on the bank behind it
"""
import numpy as np
from PIL import Image

from sp_dress_kit import trimmed
from sp_layers_west_kit import image, rgba, strip, toned, turned
from sp_zone_ravine_planes import planed
from sp_zone_ravine_stones import ART, stone

EDGE, UNDER = (26, 38, 50), (54, 42, 44)
BLADE = [(236, 218, 142), (226, 192, 114), (200, 146, 78), (156, 92, 54)]
# the lip of the kit's own long straw: its first row, how thick it lies
MAT_ROW, THICK = 16, 8
# how far a hem lies in over the deck, out past its end, and hangs
INSIDE, TALL = 9, 26
# in the cool of the rock over them
COOL = (196, 214, 226)


def fallen(i, reach):
    """how many rows the straw has come down, `i` columns past the edge"""

    return round(7 * (i / reach) ** 1.9)


def hem(seed, reach, from_column):
    chance = np.random.default_rng(seed)
    mat = rgba(Image.open(ART / 'top-sp-ravine.png').convert('RGBA'))
    out = np.zeros((TALL, INSIDE + reach, 4), float)
    for i in range(reach):
        x, top = INSIDE + i, 2 + fallen(i, reach)
        thick = THICK - i // 3 - int(chance.integers(0, 2))
        out[top:top + thick, x] = mat[MAT_ROW:MAT_ROW + thick, from_column + i]
        out[top + thick, x] = (*EDGE, 255)

    # tongues of it hang on down, the longest a few columns in from the tip
    for i in range(-INSIDE + 2, reach, 2):
        if chance.random() < 0.25:
            continue

        x, top = INSIDE + i, 2 + fallen(max(0, i), reach) + THICK - 3
        long = int(chance.integers(3, 7) + max(0, 6 - abs(i - reach + 4)))
        for down in range(long):
            column = min(out.shape[1] - 1, x + (down > long * 0.6))
            if top + down < TALL:
                out[top + down, column] = (*BLADE[min(3, 1 + down * 3 // long)], 255)

        if top + long < TALL:
            out[top + long, min(out.shape[1] - 1, x + 1)] = (*UNDER, 255)

    # and a few blades still stand on its turn
    for i in range(-3, reach - 1, 3):
        for up in range(int(chance.integers(1, 4))):
            row = 2 + fallen(max(0, i), reach) - up
            if row >= 0:
                out[row, INSIDE + i + (up > 1)] = (*BLADE[int(up < 1)], 255)

    return image(out)


def block(name, light, over=False, hanging=False, seed=1):
    one = turned(stone(name)) if over else stone(name)
    one = one.transpose(Image.Transpose.FLIP_TOP_BOTTOM) if hanging else one

    return toned(planed(one, seed, arris=(0.74, 0.52)), light, 0.8, COOL)


def laid(parts, wide, tall):
    """(stone, x, foot row, light, turned, upside down), the farthest first, what shows between them dark"""
    stones = [(block(name, light, over, hanging, i + 3), x, foot) for i, (name, x, foot, light, over, hanging) in enumerate(parts)]

    return rgba(strip(wide, stones, height=tall))


def shut(values, box):
    """no far thing is seen through the joints of a wall"""
    left, top, right, foot = box
    part = values[top:foot, left:right]
    part[part[..., 3] == 0] = (*EDGE, 255)

    return values


CAVE = [
    ('hump', 8, 32, 0.66, True, False), ('dome', 4, 30, 0.76, False, False), ('nub', 36, 30, 0.72, True, False),
]
ARCH = [('crag', 0, 33, 0.76, True, False), ('nub', 31, 33, 0.84, False, False)]
def build():
    hems = {'ra-hem-r-a': hem(3, 9, 40), 'ra-hem-r-b': hem(8, 7, 120), 'ra-hem-l-a': turned(hem(14, 9, 200)), 'ra-hem-l-b': turned(hem(21, 7, 300))}

    return {
        **hems,
        'ra-crest-cave': image(shut(laid(CAVE, 55, 31), (4, 24, 50, 31))),
        'ra-crest-arch': trimmed(image(laid(ARCH, 52, 33))),
    }
