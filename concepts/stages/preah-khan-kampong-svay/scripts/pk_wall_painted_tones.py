"""Brings the stones of `wall-face-2` to a few flat tones each: every stone keeps its own light and shade, its cracks and its
chipped corners, and takes the colours of its kind."""
from functools import cache

import numpy as np

from pk_wall_painted_cut import LUMA, solid
from pk_wall_painted_stones import is_moss, moved, outline, owned, stones, wall

# dark to light: the stone's lower edge, its shade, its own colour, two lights, its worn upper edge
RAMPS = {
    'rust': ((66, 34, 26), (110, 55, 35), (128, 65, 40), (143, 76, 46), (180, 104, 62), (224, 146, 88)),
    'red': ((58, 28, 25), (95, 43, 34), (113, 51, 39), (127, 60, 45), (162, 84, 59), (208, 128, 84)),
    'wine': ((44, 26, 26), (70, 36, 33), (84, 43, 38), (97, 52, 44), (128, 74, 57), (172, 110, 78)),
    'brown': ((52, 36, 29), (80, 54, 40), (101, 69, 49), (118, 82, 58), (148, 106, 72), (196, 146, 98)),
    'sand': ((70, 50, 37), (112, 82, 57), (142, 106, 72), (163, 125, 85), (190, 151, 104), (232, 192, 134)),
}
JOINTS = ((31, 25, 25), (44, 33, 30))
LICHEN = ((134, 117, 80), (166, 146, 100), (196, 176, 124))
MOSS = ((52, 50, 27), (84, 76, 32), (118, 104, 42))
# where one tone ends and the next begins, in shares of the stone's middle light
BREAKS = (0.66, 0.93, 1.07, 1.3, 1.7)
# and on a stone painted so evenly that all of its face would be one tone
CLOSER = (0.66, 0.95, 1.05, 1.3, 1.7)
# the light a joint has at its deepest, and that of a stone's darkest edge
DEEP, EDGE = 24, 35


def kind_of(colour):
    red, green, blue = colour
    if green > 0.5 * red:
        return 'sand'
    if green < 0.4 * red:
        return 'red'
    if blue < 0.225 * red:
        return 'rust'

    return 'wine' if red < 90 else 'brown'


@cache
def kinds():
    """The kind of every stone of the wall, by its number."""
    art, own = wall(), stones()

    return {number: kind_of(np.median(art[own == number], 0)) for number in range(1, own.max() + 1)}


def calmed(tones, near=None, rounds=2, least=2):
    """A pixel with fewer than so many neighbours of its tone takes the one most of them have, on the same stone."""
    near = np.zeros_like(tones) if near is None else near
    out = tones.copy()
    for _ in range(rounds):
        beside = np.stack([moved(out, (y, x)) for y in (-1, 0, 1) for x in (-1, 0, 1) if x or y])
        same = np.stack([moved(near, (y, x)) for y in (-1, 0, 1) for x in (-1, 0, 1) if x or y]) == near
        votes = np.stack([((beside == tone) & same).sum(0) for tone in range(out.max() + 1)])
        alone = np.take_along_axis(votes, out[None], 0)[0] < least
        out = np.where(alone, votes.argmax(0), out)

    return out


@cache
def tones(breaks=BREAKS):
    """Every pixel's tone: 0 to 5 on a stone by the stone's own middle light."""
    light, near = wall() @ LUMA, owned()
    own = stones()
    middle = np.array([1.0, *[np.median(light[own == number]) for number in range(1, own.max() + 1)]])

    return calmed(np.searchsorted(breaks, light / middle[near]), near)


def ramped(light, colours, first, last):
    index = ((light - first) / (last - first) * len(colours)).astype(int)

    return np.array(colours, float)[np.clip(index, 0, len(colours) - 1)]


@cache
def stone(number, breaks=BREAKS):
    """One stone in its tones."""
    box, mask = outline(number)
    art, tone = wall()[box], tones(breaks)[box]
    light, kind = art @ LUMA, kinds()[number]
    out = np.array(RAMPS[kind], float)[tone]

    crack = (stones()[box] != number) & (light < EDGE)
    out[crack] = np.array(JOINTS, float)[(light[crack] > DEEP).astype(int)]
    if kind in ('sand', 'brown'):
        pale = art[..., 1] > 0.7 * art[..., 0]
        out[pale] = ramped(light, LICHEN, 100, 170)[pale]
    moss = is_moss(art)
    out[moss] = ramped(light, MOSS, 40, 110)[moss]

    return np.dstack([out, mask * 255.0])


def toned(piece, ramp, breaks, rounds=1, least=2):
    """A piece of another sheet in a few tones: `breaks` is the light each next tone of the ramp begins at."""
    out = piece.copy()
    tone = calmed(np.searchsorted(breaks, piece[..., :3] @ LUMA), rounds=rounds, least=least)
    out[..., :3] = np.array(ramp, float)[tone] * solid(piece)[..., None]

    return out


def flat(piece, tones, lines=0):
    """The same thing in a few tones of its own, each from one light to the next, and no pixel alone in its tone but in the
    first so many rows, which are fine lines."""
    on = solid(piece)
    light = piece[..., :3] @ LUMA
    breaks = np.unique(np.percentile(light[on], np.linspace(0, 100, tones + 1)[1:-1], method='lower'))
    band = np.searchsorted(breaks, light)
    ramp = [np.median(piece[on & (band == i), :3], 0) for i in range(len(breaks) + 1)]
    out = toned(piece, ramp, breaks, 1, 2)
    out[:lines] = toned(piece[:lines], ramp, breaks, 0)

    return out
