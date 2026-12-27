"""The paintings of the rest of the Laterite Road at their own pixel grid (`road-…-own`: one painted pixel is one pixel of the
file), off the magenta, their stones in the tones of the sample's dike."""
from functools import cache

import numpy as np
from PIL import Image

from pk_hall_painted_roof_stones import HALVES
from pk_wall_painted_cut import LUMA, PAINTINGS
from pk_wall_painted_sheets import numbered
from pk_wall_painted_stones import grown, moved
from pk_wall_painted_tones import calmed

# more pink than the first is the key, and of a thin thing only what is pinker than the second is tinted by it; how far from
# there a clean pixel is looked for
KEY, TINTED, REACH = 26, 4, 3
# the land in the scene: so much green beside its red, so much at the least, so little blue beside that; and the haze
STRAW, HAZE = (0.62, 96, 0.52), 0.85
# where a stone goes from one tone to the next, in shares of its middle light
BREAKS = (0.66, 0.92, 0.97, 1.03, 1.08, 1.3, 1.6)
# a pixel with fewer neighbours of its own tone than this is speckle
LONELY = 2


@cache
def own(name):
    return np.array(Image.open(PAINTINGS / f'{name}-own.png').convert('RGB')).astype(float)


def off_the_key(name, box, thin=False):
    """A thing of a sheet. Its rim is tinted by the key and takes the nearest pixel that is not; a spoke is all rim."""
    x0, y0, x1, y1 = box
    art = np.pad(own(name), ((8, 8), (8, 8), (0, 0)), mode='edge')[y0:y1 + 16, x0:x1 + 16]
    pink = np.minimum(art[..., 0], art[..., 2]) - art[..., 1]
    key, out = pink > KEY, art.copy()
    rim = grown(key, 1) & ~key & ((not thin) | (pink > TINTED))
    todo = rim.copy()
    steps = range(-REACH, REACH + 1)
    for x, y in sorted(((x, y) for x in steps for y in steps), key=lambda step: step[0] ** 2 + step[1] ** 2):
        found = todo & moved(~key & ~rim, (y, x))
        out[found] = moved(art, (y, x))[found]
        todo &= ~found

    return np.dstack([out, (~key & ~todo) * 255.0])[8:-8, 8:-8]


def before_the_land(name, box):
    """A thing of the scene, without the sky, the wood and the field behind it: those are green, or straw with little blue."""
    x0, y0, x1, y1 = box
    art = own(name)[y0:y1, x0:x1]
    red, green, blue = (art[..., channel] for channel in range(3))
    straw = (green > STRAW[0] * red) & (green > STRAW[1]) & (blue < STRAW[2] * green)
    land = straw | (blue > HAZE * red)

    return np.dstack([art, ~land * 255.0])


def halves_of(light, number, middle):
    """The half tone of every pixel by its own stone's middle light, without speckle."""
    raw = np.searchsorted(BREAKS, light / middle[number])

    return HALVES[calmed(raw, number, rounds=2, least=LONELY)]


def stones_of(piece):
    """Every stone's number in a piece of a wall, 0 in the joints, and the middle light of each."""
    padded = np.pad(piece, ((2, 2), (2, 2), (0, 0)))
    number, middle = numbered(padded, padded[..., :3] @ LUMA)

    return number[2:-2, 2:-2], middle
