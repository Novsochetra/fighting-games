"""What nobody should have to look for in a photograph: where the kit would be seen through a painted wall, and where a joint
has become a black lump."""
import numpy as np

from pk_wall_painted_cut import FIRST, LUMA, solid
from pk_wall_painted_stones import grown, parts

# the screen's first column is this offset of the zone
SCREEN = 330
# a square so wide and nowhere lighter than this in the finished screen is no joint any more
LUMP, NEAR_BLACK = 5, 36.5


def pieces_of(mask):
    """The size and the first column and row of everything that hangs together in a mask, the widest first."""
    found = parts(mask)
    boxes = []
    for number in np.unique(found[found > 0]):
        rows, columns = np.nonzero(found == number)
        boxes.append((int(np.ptp(columns)) + 1, int(np.ptp(rows)) + 1, int(columns.min()), int(rows.min())))

    return sorted(boxes, key=lambda box: -box[0] * box[1])


def bare(front, masses):
    """Every point the kit fills has to lie under a painted stone."""
    for first, past, top, foot in masses:
        open_there = ~solid(front[top:foot, first - SCREEN - FIRST:past - SCREEN - FIRST])
        for wide, high, column, row in pieces_of(open_there):
            print(f'kit shows {wide} x {high} at offset {column + first}, row {row + top}')


def lumps(on):
    dark = np.pad(solid(on) & (on[..., :3] @ LUMA < NEAR_BLACK), LUMP)
    inner = ~grown(~dark, LUMP // 2)
    for wide, high, column, row in pieces_of(inner):
        at, first = column - LUMP - LUMP // 2 + FIRST, row - LUMP - LUMP // 2
        print(f'black {wide + LUMP - 1} x {high + LUMP - 1} at offset {at + SCREEN} (column {at}), row {first}')
