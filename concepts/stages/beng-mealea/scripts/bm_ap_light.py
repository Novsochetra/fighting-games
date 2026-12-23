"""The light in her: how a drawn frame of her looks with it gone, half gone, or turned the gold of a lamp."""
import numpy as np

from bm_ap_curve import line_through, smooth
from bm_ap_inks import CLEAR, COLOURS, DIM_INKS, FACE_INKS, GOLD_INKS, HAIR_INKS, WARM_INKS
from bm_ap_rim import held


def turned_to(*pairs):
    """Every ink of her, and which one it becomes."""
    table = np.arange(len(COLOURS))
    for inks, become in pairs:
        table[list(inks)] = become

    return table


# her last lines, from the middle of her face: the edge of it, her closed lashes, her nose and her mouth, then the parting,
# the light on her crown and the strand beside her cheek
STROKES = (
    (HAIR_INKS[3], [(3, -24), (-1, -16), (-9, -10), (-11, -5), (-11, 4), (-9, 11), (-5, 16), (1, 18), (6, 16), (9, 10), (11, 3), (12, -6), (10, -16),
            (6, -22), (3, -24)]),
    (HAIR_INKS[3], [(-7, -4), (-4, -2), (0, -4)]), (HAIR_INKS[3], [(4, -4), (6, -3), (9, -4)]), (HAIR_INKS[3], [(4, 5), (6, 5)]), (HAIR_INKS[3], [(1, 11), (3, 11)]),
    (HAIR_INKS[4], [(-2, -32), (1, -28), (3, -24)]), (HAIR_INKS[4], [(-26, -19), (-21, -23), (-15, -24)]), (HAIR_INKS[4], [(-13, -21), (-9, -22), (-5, -20)]),
    (HAIR_INKS[4], [(-18, -10), (-19, 6), (-20, 20), (-16, 34)]), (HAIR_INKS[4], [(4, 21), (4, 28), (0, 36)]),
)
DIMS = (*DIM_INKS, FACE_INKS[1])
# only her outline stays as dark as it was, or her hair would close into one black shape
UNLIT = turned_to((HAIR_INKS, (HAIR_INKS[0], HAIR_INKS[1], HAIR_INKS[1], HAIR_INKS[2], HAIR_INKS[2], HAIR_INKS[3], HAIR_INKS[3], DIMS[0])), (FACE_INKS, (HAIR_INKS[2], *DIMS, DIMS[3])),
                  (GOLD_INKS, (HAIR_INKS[2], DIMS[0], *DIMS)))
HALF = turned_to((HAIR_INKS, (HAIR_INKS[0], HAIR_INKS[1], HAIR_INKS[2], HAIR_INKS[2], HAIR_INKS[3], HAIR_INKS[4], HAIR_INKS[4], DIMS[3])),
                 (FACE_INKS, (DIMS[0], DIMS[1], DIMS[2], DIMS[3], FACE_INKS[2], FACE_INKS[2])),
                 (GOLD_INKS, (DIMS[0], DIMS[1], DIMS[2], DIMS[3], FACE_INKS[2], FACE_INKS[2])))
# the gold lies only where her hair shone; the body of it goes a calm green-grey, step for step
SHINE = turned_to((HAIR_INKS[5:], GOLD_INKS[3:]))
SKIN = turned_to((FACE_INKS, GOLD_INKS))
# on its way there: the light of it alone, then all but its shade
BLUSH = turned_to((FACE_INKS[4:], GOLD_INKS[4:]))
GLOW = turned_to((FACE_INKS[3:], GOLD_INKS[3:]))
WARMED = turned_to((HAIR_INKS, (*WARM_INKS, WARM_INKS[3], GOLD_INKS[2], GOLD_INKS[4], GOLD_INKS[5])), (GOLD_INKS[3:], GOLD_INKS[3:]))


def away_from(grid, middle):
    y, x = np.mgrid[: grid.shape[0], : grid.shape[1]]

    return np.hypot(x - middle[0], (y - middle[1]) * 0.9), y - middle[1], x


def from_face(near, far):
    """Her light as it goes out or comes back: whole within `near` of the middle of her face, gone past `far`."""

    def lit(grid, middle):
        # a strand catches it a little further out than the next
        away, _, x = away_from(grid, middle)
        away = away + 5 * np.sin(x * 1.3)

        return np.select([away < near, away < far], [grid, HALF[grid]], UNLIT[grid])

    return lit


def lines(grid, middle):
    """The last that is seen of her as she goes and the first as she comes: one line all round her hair, and a few drawn
    by hand within it."""
    inside = held(grid != CLEAR)
    out = np.where(inside & ~held(inside), HAIR_INKS[4], CLEAR)
    out[np.isin(grid, GOLD_INKS)] = DIM_INKS[2]
    for ink, points in STROKES:
        x, y = zip(*line_through(smooth(np.array(points) + middle, 40)))
        out[y, x] = ink

    return out


def warm(grid, _):
    """All of her as she goes home."""
    return WARMED[SKIN[grid]]


def gleaming(skin, down=None):
    """The gold comes into her face first, the `skin` it has reached, then on the shine of her hair, from
    her crown to so many pixels below the middle of her face."""

    def lit(grid, middle):
        _, below, x = away_from(grid, middle)
        shines = down is not None and below + 5 * np.sin(x * 1.3) < down

        return skin[np.where(shines, SHINE[grid], grid)]

    return lit
