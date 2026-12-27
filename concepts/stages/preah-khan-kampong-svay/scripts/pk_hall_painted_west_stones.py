"""Lays whole stones of ChatGPT's paintings into the hall left of the split tower. A wall is one layer: how light each pixel is,
the kind of its stone, and the stone's own number, which is negative in a joint; `pk_hall_painted_fall_light.py` gives it its
colours, so that the hall and the way down into it are of one stone and lie in one light."""
import numpy as np

from pk_hall_painted_fall_light import coloured
from pk_hall_painted_fall_stones import KIND, KINDS, LIGHT, STONE
from pk_hall_painted_west_find import corner, lifted
from pk_wall_painted_cut import lay_on, solid
from pk_wall_painted_lay import SIDES, jointed
from pk_wall_painted_stones import moved
from pk_wall_painted_tones import calmed

SOURCES = {'a': 'gal-landing', 'b': 'gal-landing-2', 'f': 'gal-fall', 'p': 'gal-landing-parts', 'r': 'gal-roofs-2', 'w': 'wall-face-2'}
# the hall's first row, counted from the first of the way down
TOP = 684
# how light a joint is, in its middle and beside a stone
JOINT, BESIDE = 12.5, 16
# a face has a few flat tones: so many steps of lightness are one, and fewer neighbours of its own make a pixel speckle
TONE, LONELY = 1.6, 3
# no mark is lighter or darker than so many times its stone, but for a stone's own light upper edge
MOST, LEAST = 1.45, 0.45
AIR = 0
# a joint that is no higher than twice this has a stone over and under it
JOINTED = 3
# the colours of the last sun along an edge: where it lies in the pour or the open, and under a roof
EDGE = ((238, 166, 92), (201, 133, 69))
IN_THE_OPEN, UNDER_A_ROOF = len(KINDS), len(KINDS) + 1


def empty(size):
    return np.zeros((*size[::-1], 3))


def lay_stone(on, how, light, column, row):
    """`how`: a source's letter, a column and row in the stone there, its kind; then how many columns wider and rows higher it is,
    and whether it is turned over. It has its dark joint round it where it lies on others."""
    letter, x, y, kind, *more = how
    piece = lifted(SOURCES[letter], (x, y), *more)
    there = np.zeros((*on.shape[:2], 4))
    lay_on(there, piece, column, row)
    own = solid(there)
    ring = np.any([moved(own, step) for step in SIDES], 0) & ~own & (on[..., STONE] != AIR)
    number = np.abs(on[..., STONE]).max() + 1
    on[ring, LIGHT], on[ring, STONE] = JOINT, -number
    on[own, LIGHT] = np.clip(there[own, 0] / 100, LEAST, MOST) * light
    on[own, KIND], on[own, STONE] = KINDS.index(kind), number

    return on


def laid(size, stones, on=None):
    """`stones`: (how, light, column, row), the hindmost first."""
    on = empty(size) if on is None else on
    for how, light, column, row in stones:
        lay_stone(on, how, light, column, row)

    return on


def as_painted(letter, shift, *stones):
    """Stones that keep their places to each other as in their painting, moved together: (column, row, kind, light, and what
    else `lay_stone` takes)."""
    across, down = shift
    out = []
    for x, y, kind, light, *more in stones:
        left, top = corner(SOURCES[letter], (x, y))
        out.append(((letter, x, y, kind, *more), light, left + across, top + down))

    return out


def joined(layer, inside=None):
    """The dark between the stones. `inside`: where no air is, even if no stone is near."""
    grey = np.dstack([np.repeat(layer[..., :1], 3, -1), (layer[..., STONE] != AIR) * 255.0])
    grey = jointed(grey, ((JOINT,) * 3, (BESIDE,) * 3))
    new = solid(grey) & (layer[..., STONE] == AIR)
    if inside is not None:
        deep = inside & ~solid(grey)
        grey[deep], new = (JOINT, JOINT, JOINT, 255), new | deep
    layer[new, LIGHT], layer[new, STONE] = grey[new, 0], -1

    return layer


def up_to_their_ends(layer, past=0):
    """Where a wall that is open to its right is: in each row up to its last stone, in a joint as far as the shorter of the two it
    parts. `past`: so many columns more."""
    there = layer[..., STONE] != AIR
    ends = np.where(there.any(1), there.shape[1] - there[:, ::-1].argmax(1), 0)
    ends = np.max([np.roll(ends, step) for step in range(-JOINTED, JOINTED + 1)], 0)

    return np.arange(there.shape[1]) < np.minimum(ends + past, there.shape[1])[:, None]


def calm(layer):
    """In flat tones, without a pixel alone in its own."""
    out, names = layer.copy(), layer[..., STONE].astype(int)
    steps = np.round(layer[..., LIGHT] / TONE).astype(int)
    out[..., LIGHT] = np.where(names > 0, calmed(steps, names, least=LONELY), steps) * TONE

    return out


def painted(layer, top=0):
    """In its colours. `top`: the row of the screen its first one is."""
    colours = coloured(calm(layer), TOP + top)[..., :3]
    for kind, edge in zip((IN_THE_OPEN, UNDER_A_ROOF), EDGE):
        colours[(layer[..., KIND] == kind) & (layer[..., STONE] > 0)] = edge

    return np.dstack([colours, (layer[..., STONE] != AIR) * 255.0])
