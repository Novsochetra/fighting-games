"""The plants and the post before the road of Baray's Edge, each once, from one painting made for this place
(`rework/ed-front-2`): one dark thing to a screen, in a lower corner, with no line and no rim round it, so
that the bright lake lies deeper behind it. On the low floors none reaches a raider's knees.
"""
from functools import lru_cache

import numpy as np
from PIL import Image

from np_art import labelled, painting, trimmed
from np_settle import settled
from np_zone_edge_kit import blank, lay, lit, unplummed
from np_zone_edge_stone import REWORK

# where each stands in the painting, on 307 columns, and how many columns the painting is drawn on for it; the
# dragonfly over the first is left out: so small it is a pale crumb
OWN = 307
THINGS = {
    'cattails': ((8, 28, 88, 88), OWN), 'bent': ((88, 20, 140, 88), OWN), 'lotus': ((144, 20, 221, 88), OWN),
    'seeds': ((226, 20, 297, 88), OWN), 'post': ((16, 108, 73, 187), OWN), 'grass': ((92, 98, 188, 187), 256),
    'fern': ((203, 102, 290, 188), OWN),
}
# the light on what is green, and on old wood
SUN = (0.8, 0.86, 0.66), (0.78, 0.76, 0.66)
# (thing, column of the layer, rows that stand over the screen's foot)
STANDS = [('cattails', 420, 47), ('lotus', 660, 40), ('grass', 880, 48), ('post', 1322, 45), ('seeds', 1518, 38),
          ('bent', 1700, 42)]


def without_crumbs(cut, smallest=5):
    """What hangs together, also over a corner, as a thin stem does."""
    solid = np.asarray(cut)[..., 3] > 0
    labels, _ = labelled(solid)
    sizes = np.bincount(labels.ravel())
    pixels = np.asarray(cut).copy()
    pixels[sizes[labels] < smallest] = 0

    return trimmed(Image.fromarray(pixels))


def browned(piece):
    """The rose of torn edges and of the reeds' heads swung round to a dry brown."""
    pixels = np.asarray(piece).astype(float)
    red, green, blue = (pixels[..., i].copy() for i in range(3))
    rose = np.clip(red - green - 16, 0, None)
    pixels[..., 1] = green + rose * 0.22
    pixels[..., 2] = np.minimum(blue, pixels[..., 1] * 0.74)
    pixels[..., 0] = red - rose * 0.26

    return Image.fromarray(pixels.round().astype(np.uint8))


@lru_cache(maxsize=None)
def thing(name):
    """In the shade before the light: its red a dry brown, its darks the lake's deep jade."""
    box, wide = THINGS[name]
    drawn = painting(str(REWORK / 'ed-front-2.png'), width=wide, colours=32)
    cut = drawn.crop(tuple(round(edge * wide / OWN) for edge in box))
    piece = without_crumbs(cut)
    plain = unplummed(piece)
    shaded = lit(plain if name == 'post' else browned(plain), SUN[name == 'post'], 1.0, shade='#0f2a26', deep=0.75, below=100)

    return settled(shaded, 0.025)


def front():
    canvas = blank(2147)
    for name, x, shown in STANDS:
        lay(canvas, thing(name), x, 216 - shown + thing(name).height)

    return canvas
