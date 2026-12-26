"""The cleft in the Ravine's west face, by the road in: no lamp in it, only rock gone blue in its own shade
(`dress/ra-den.png`, laid `'behind'`). The monitor whose den it is lies half out of it: sp_painted_small.py.
"""
import numpy as np
from PIL import Image

from sp_layers_west_kit import image, rgba, strip, turned
from sp_zone_ravine_planes import AWAY, GREY
from sp_zone_ravine_stones import stone

WIDE, TALL = 52, 36
HOLE = (20, 31, 43)
# what the day still finds in there: the upper edges of the nearest stones
CAUGHT = np.array([(112, 116, 108), (158, 140, 114)], float)
# (stone, x, foot row, turned, upside down, how deep it lies in the shade): the farthest first
INSIDE = [
    ('long', 12, 12, True, True, 1), ('hump', -6, 27, False, False, 1), ('low', 24, 20, True, True, 1),
    ('wedge', -9, 37, False, False, 0), ('nub', 10, 36, True, False, 0),
]
# the stone at the back that hides the monitor's tail
LAST = ('crag', 35, 40, False, False, 0)


def in_shade(name, x, foot, over, hanging, depth):
    values = rgba(stone(name))
    light = values[..., :3] @ GREY
    steps = np.clip(np.digitize(light, (52, 88, 124, 164)) - depth, 0, 4)
    values[..., :3] = AWAY[steps]
    one = turned(image(values)) if over else image(values)
    one = one.transpose(Image.Transpose.FLIP_TOP_BOTTOM) if hanging else one

    return (one if depth else caught(one), x, foot)


def caught(picture):
    """two rows of the day on what looks up"""
    values = rgba(picture)
    solid = values[..., 3] > 0
    inside = solid & np.roll(solid, 1, axis=0) & (values[..., :3] @ GREY > 60)
    for down, tone in ((0, CAUGHT[1]), (1, CAUGHT[0])):
        for x in range(solid.shape[1]):
            rows = np.nonzero(inside[:, x])[0]
            if len(rows) > 3 and rows[0] < solid.shape[0] * 0.5 and (x * 7 // 5) % 6:
                values[rows[0] + down, x, :3] = tone

    return image(values)


def den():
    values = rgba(strip(WIDE, [in_shade(*one) for one in (*INSIDE, LAST)], height=TALL))
    values[values[..., 3] == 0] = (*HOLE, 255)

    return image(values)


def build():
    return {'ra-den': den()}
