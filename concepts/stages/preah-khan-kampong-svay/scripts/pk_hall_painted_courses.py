"""The courses of the split tower. Each stone of a course fills the room between what lies over and under it, some painted rows
higher where it must be, and not all to the same row, so that no joint is one ruled line across the tower.
`pk_hall_painted_tower.py` lays them."""
import numpy as np

from pk_hall_painted_roof_stones import JOINT, retoned
from pk_hall_painted_walls import outer_end
from pk_wall_painted_cut import LUMA, lay_on, solid
from pk_wall_painted_fitted import fitted
from pk_wall_painted_stones import grown, moved

# also under a stone that ends higher than the one beside it, so many rows are the dark of a joint
UNDER_IT = 5
# the uppermost stones: their tone along the sky, how far it goes down between two of them, and how
# many columns are no more than a joint
CROWN, NOTCH, NEAR = 4, 2, 4
# the number of what the light of the split has
GOLD = -1
# a row of a stone with less light than this share of its middle's, and how many such rows there are at the most
DIM, JOINT_ROWS = 0.85, 2
# how many rows of joint one stone after the other has over it and under it, and how many rows a stone may grow or move
OVER, UNDER, MOST = (-1, 0, 0, -1, 1, 0, 0), (1, 0, 1, 0, 2, 0, 1), 3


def room(taken, there, step):
    """How many rows a stone can go up or down before it lies against another."""
    for rows in range(1, MOST + 2):
        if (moved(there, (step * rows, 0)) & taken).any():
            return rows - 1

    return MOST + 1


def without_its_joint(art, there):
    """A stone's first row is the joint over it where it is painted that dark."""
    light, out = art[..., :3] @ LUMA, there.copy()
    middle = np.median(light[there])
    for row in np.flatnonzero(there.any(1))[:JOINT_ROWS]:
        if np.median(light[row][there[row]]) > DIM * middle:
            break
        out[row] = False

    return out


def filled(art, there, taken, number):
    """A stone in its place, as high as the room it has."""
    rows, columns = np.flatnonzero(there.any(1)), np.flatnonzero(there.any(0))
    box = np.s_[rows[0]:rows[-1] + 1, columns[0]:columns[-1] + 1]
    piece = np.dstack([art[..., :3], there * 255.0])[box]
    up, down = room(taken, there, -1) - OVER[number % len(OVER)], room(taken, there, 1) - UNDER[number % len(UNDER)]
    up, down = max(min(up, MOST), -1), max(min(down, MOST), -1)
    higher = max(up + down, 0)

    return lay_on(np.zeros_like(art), fitted(piece, 0, higher) if higher else piece, columns[0], rows[0] - up)


def settled(part, own):
    """All stones of a course; its first and last row are what lies over it and under it."""
    out, taken = np.zeros_like(part), own > 0
    taken[[0, -1]] = True
    for number in np.unique(own[own > 0]):
        whole = own == number
        there = without_its_joint(part, whole)
        taken &= ~whole
        lay_on(out, filled(part, there, taken, number), 0, 0)
        taken |= solid(out)

    return out


def uppermost(out, edge):
    """The top of the ruin: the sky goes a little way down between its stones, and along it they have a light edge."""
    there = solid(out)
    tops = np.where(there.any(0), there.argmax(0), len(out))
    beside = [np.min([np.roll(tops, way * step) for step in range(1, NEAR + 1)], 0) for way in (1, -1)]
    lower = np.maximum(*beside) + NOTCH < tops
    sky = np.arange(len(out))[:, None] < np.where(lower, np.maximum(*beside) + NOTCH, tops)
    along = there & (moved(sky, (1, 0)) | ~moved(there, (1, 0)) & sky)

    return retoned(out, along & ~edge, lambda _tone: CROWN), sky


def course(art, own, middles, rows, high, under_the_sky=False):
    """The stones of one course, their gold, and all between them the dark of a joint. `rows`: of the sheet; `high`: how many it
    has here, and one more is given at either end. `own`: GOLD where the light of the split is."""
    first, past = rows
    part, numbers = (np.pad(one[first:past], ((1, high - past + first + 1), *[(0, 0)] * (one.ndim - 1))) for one in (art, own))
    out = settled(part, np.where((middles[numbers] >= first) & (middles[numbers] < past), np.maximum(numbers, 0), 0))
    gold = numbers == GOLD
    out[gold] = part[gold]

    lower = np.pad(solid(out), ((UNDER_IT, 0), (0, 0)))
    under = np.any([lower[step:step + len(out)] for step in range(UNDER_IT + 1)], 0)
    whole, columns = np.dstack([out[..., :3], under * 255.0]), np.arange(out.shape[1])
    between = (columns >= outer_end(whole, True)) & (columns <= outer_end(whole, False)) & ~solid(out)
    between[[0, -1]] = False
    if under_the_sky:
        out, sky = uppermost(out, gold)
        between &= ~sky
    beside = between & grown(solid(out), 1)
    out[between] = (*JOINT[0], 255)
    out[beside, :3] = JOINT[1]

    return out
