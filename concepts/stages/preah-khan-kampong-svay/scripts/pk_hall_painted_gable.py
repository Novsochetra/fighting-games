"""The fallen gable of the court, behind which the last hidden raider crouches: that of the sheet `gal-court-parts`, its point
toward the door, its slab in one brown, the broken side and the stones it came to rest on each in their own.

    ~/flux3-env/bin/python pk_hall_painted.py gable
"""
import numpy as np

from pk_hall_painted_east_tones import in_tones
from pk_hall_painted_keep import kept
from pk_hall_painted_roof_stones import JOINT, retoned
from pk_sheet import keyed
from pk_wall_painted_cut import LUMA, painting, solid

SHEET, BOX = 'gal-court-parts', (282, 8, 354, 60)
# in the box: (first column, first row, past the last), the later over the earlier. First the slab with its leaf, then the two
# stones under it, the right one in two boxes, and the end of a third in the dark
OWN = ((1, (0, 0, 72, 52)), (3, (11, 38, 33, 52)), (4, (54, 38, 72, 52)), (4, (45, 42, 54, 52)), (5, (0, 38, 11, 52)))
SIDE, STONES = 2, ('sand', 'umber', 'umber', 'brown', 'umber')
# in the dark under the slab
SHADED, DIM = 5, 2.5
# the side it broke off at is redder than its face: from this column on, down to this row
SIDE_FROM, SIDE_TO, RED = 60, 39, 0.42
DARK = 38
# the hollow under it goes down to the floor
FLOOR = 50
# the last sun: on the first row of its sloping edge, and less of it on the next
SUNNY, SUN = 100, (4.5, 3.5)
# the zone's offset of its first column, and the screen's row of its first
LEFT, TOP = 764, 93


def numbered(piece):
    own, share = np.zeros(piece.shape[:2], int), piece[..., 1] / np.maximum(piece[..., 0], 1)
    for number, (x0, y0, x1, y1) in OWN:
        own[y0:y1, x0:x1] = number
    side = share < RED
    side[:, :SIDE_FROM] = side[SIDE_TO:] = False
    own[side] = SIDE

    return np.where(solid(piece) & (piece[..., :3] @ LUMA > DARK), own, 0)


def below(mask):
    return np.pad(mask, ((1, 0), (0, 0)))[:-1]


def in_the_sun(piece, done):
    lit, edge = solid(piece) & (piece[..., :3] @ LUMA > SUNNY), solid(piece) & ~below(solid(piece))
    for tone in SUN:
        done = retoned(done, edge & lit, lambda _old, new=tone: new)
        edge = below(edge)

    return done


def picture():
    x0, y0, x1, y1 = BOX
    piece = keyed(painting(SHEET)[y0:y1, x0:x1])
    own = numbered(piece)
    done = in_tones(piece, own, STONES, most=7)
    done = in_the_sun(piece, retoned(done, own == SHADED, lambda tone: min(tone, DIM)))

    there = solid(done)
    hollow = ~there & np.logical_or.accumulate(there, 0)
    hollow &= np.logical_or.accumulate(there, 1) & np.logical_or.accumulate(there[:, ::-1], 1)[:, ::-1]
    hollow[FLOOR:] = False
    done[hollow] = (*JOINT[0], 255)

    return done


if __name__ == '__main__':
    kept('hide-pediment', picture(), 40, camera=LEFT, top=TOP, sink=1)
