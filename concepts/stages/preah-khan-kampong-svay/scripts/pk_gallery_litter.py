"""What time has left on the paving: dry leaves, a little blown sand, a tuft in a joint, a root over the edge. Each is
the painter's, off one of his three sheets, and no wider than a cell.
"""
import numpy as np

from pk_gallery_paving import DUST, laid_on, native
from pk_gallery_tone import aged
from pk_gallery_under import root
from pk_sheet import cut, light, regions, solid
from pk_sheet_runs import is_straw, mirrored, touching
from pk_sheet_stones import is_dark, mixed

# single leaves at the painter's own size, as a halving leaves only crumbs of them; then on the halved sheets his
# court's sand, his road's tufts and his fig's thin root
LEAVES = [(246, 31, 262, 39), (260, 28, 275, 38), (439, 27, 454, 37), (451, 30, 467, 38)]
SAND = [(143, 25, 158, 30), (189, 25, 204, 30)]
TUFTS = [(181, 12, 195, 19), (214, 12, 229, 19)]
CREEPER = (222, 41, 234, 55)


def alone(values, keep):
    """The largest thing of a mask by itself."""
    left, top, right, low, _ = max(regions(keep, join=1), key=lambda one: one[4])

    return np.where(keep[..., None], values, 0)[top:low, left:right]


def leaf(box):
    """A dry leaf or two with their own lines, off the paving they are painted on."""
    band = cut(native(), box)
    red, green, blue = (band[..., i] for i in range(3))
    orange = solid(band) & (red - blue > 78) & (green < red * 0.68)
    line = is_dark(band) & solid(band) & (light(band) > 12)

    return aged(alone(band, orange | line & (touching(orange) | np.roll(orange, 1, 0))), 0.3, 0.3)


def sand(values, box, low=1):
    """A low drift, a row off its height, pale."""
    band = cut(values, box)
    drift = alone(band, solid(band) & (band[..., 0] - band[..., 2] > 100))
    drift = np.delete(drift, range(1, 1 + low), axis=0)

    return mixed(drift, solid(drift), DUST, 0.6)


def tuft(values, box):
    """A tuft, its foot narrowed to a joint's."""
    band = cut(values, box)
    blades = alone(band, is_straw(band) & (light(band) > 90))

    return mixed(blades, solid(blades), DUST, 0.3)


def litter(pictures, places, width):
    """Everything that lies on a run of paving, as a layer over it: (kind, which, cell, columns in, rows over the edge)."""
    kinds = {
        'leaves': [leaf(box) for box in LEAVES],
        'sand': [sand(pictures['court'], box) for box in SAND],
        'tuft': [tuft(pictures['road'], box) for box in TUFTS],
        'root': [root(pictures['gallery'], CREEPER)],
    }
    things = []
    for kind, which, cell, inside, drop in places:
        own = kinds[kind]
        art = own[which % len(own)]
        # the leaves turned round are another heap; sand and grass keep the side their light is on
        art = mirrored(art) if which >= len(own) else art
        things.append((art, cell, inside, drop))

    return laid_on(things, width)
