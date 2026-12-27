"""Finds the single stones of the painted tower on `gal-tower-2` and brings each to the tones of its kind, those of the roofs:
its mottles and pits, its light upper edge, its shade, its cracks and its chipped corners stay as painted."""
import numpy as np

from pk_hall_painted_roof_stones import JOINT, KINDS, halves_of
from pk_wall_painted_cut import LUMA, solid
from pk_wall_painted_stones import moved, parts

# darker than this is a joint; a stone is at least so many pixels, and so much lighter than a line that parts two of them
DARK, LEAST, DEEPER = 40, 22, 6
STEP, HIGHEST = 2, 90
# a stone reaches so far into the pixels round it that are too light for a joint
REACHES = 8
STEPS = ((0, 1), (0, -1), (1, 0), (-1, 0))
# shares of green to red that part wine-red from brown and brown from sand, seen in so many pixels round each
SHARES, NEAR = (0.475, 0.61), 2
# a joint as it is painted: its deepest, its sides, and the worn edge of a stone beside it, by the light each begins at
JOINTS, DEEP = (*JOINT, (68, 46, 34)), (27, 38)


def counted(names):
    """The same stones by 1, 2, 3 and so on."""
    return np.searchsorted(np.unique(names[names > 0]), names, 'right')


def labelled(mask):
    return counted(parts(mask))


def parted(light, mask, joint):
    """The stones in a mask: it is cut where a darker line runs between two of them, if the line is dark enough."""
    for step in np.arange(joint, np.percentile(light[mask], HIGHEST), STEP):
        found = labelled(mask & (light > step))
        big = [found == i for i in range(1, found.max() + 1) if (found == i).sum() >= LEAST]
        big = [one for one in big if np.median(light[one]) - step > DEEPER]
        if len(big) > 1:
            return [stone for one in big for stone in parted(light, one, step)]

    return [mask]


def by_colour(piece, own):
    """Two stones whose joint is too light to part them are still of two colours: wine-red, brown or sand."""
    share = np.where(own > 0, piece[..., 1] / np.maximum(piece[..., 0], 1), np.nan)
    steps = np.argwhere(np.ones((2 * NEAR + 1, 2 * NEAR + 1))) - NEAR
    beside = np.stack([np.where(moved(own, step) == own, moved(share, step), np.nan) for step in steps])
    kind = np.searchsorted(SHARES, np.nanmedian(np.where(own > 0, beside, 0), 0))
    for number in range(1, own.max() + 1):
        inside = own == number
        counts = np.bincount(kind[inside], minlength=len(SHARES) + 1)
        for few in np.flatnonzero(counts < LEAST):
            kind[inside & (kind == few)] = counts.argmax()

    return counted(np.where(own > 0, own * (len(SHARES) + 1) + kind, 0))


def without_dots(own):
    """A dark pixel with no other beside it is no joint, but a pit in the stone round it."""
    around = np.stack([moved(own, (y, x)) for y in (-1, 0, 1) for x in (-1, 0, 1) if x or y])

    return np.where((own == 0) & (around > 0).all(0), around.max(0), own)


def stones_of(piece):
    """Every pixel's stone by its number, 0 in the joints."""
    light = np.where(solid(piece), piece[..., :3] @ LUMA, 0)
    found, out = labelled(light > DARK), np.zeros(light.shape, int)
    for i in range(1, found.max() + 1):
        if (found == i).sum() >= LEAST:
            for stone in parted(light, found == i, DARK):
                out[stone] = out.max() + 1
    for _ in range(REACHES):
        for step in STEPS:
            free = (out == 0) & (light > DARK) & (moved(out, step) > 0)
            out[free] = moved(out, step)[free]

    return by_colour(piece, without_dots(out))


def in_tones(piece, own, kinds, most=7):
    """`own`: every pixel's stone; `kinds`: the kind of each, from the first; `most`: the lightest half tone a stone may show."""
    out, light = piece.copy(), piece[..., :3] @ LUMA
    joint = solid(piece) & (own == 0)
    out[joint, :3] = np.array(JOINTS, float)[np.searchsorted(DEEP, light[joint])]
    for number, kind in enumerate(kinds, 1):
        inside = own == number
        out[inside, :3] = KINDS[kind][np.minimum(halves_of(light, inside), most)][inside]

    return out
