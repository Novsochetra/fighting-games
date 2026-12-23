"""The stones of the wall the hoist's fall breaks on (bm_scene_pass_threads.py): each the end of a long course that
stands out of the wall, always wet, so slate at its coldest with the day along its lip, whatever lamp burns beside it."""
import numpy as np

from bm_scene_pass_fall import FALLS
from bm_scene_pass_ledges import corbel
from bm_scene_pass_parts import LEFT, TALL, WIDE
from bm_scene_pass_threads import LEDGES

# how far to both its sides the course it belongs to shows in the wall, and how deep that is
COURSE, DEEP = (17, 13), 6
# the dullest and the brightest of its faces, and its lip
FACES, LIP = (0.12, 0.5), 0.86


def boxes():
    for row, aside, half in LEDGES:
        middle = FALLS - aside - LEFT
        yield row, middle, half * 2 + 3, 15 + half // 5


def rained_on(out):
    for row, middle, wide, tall in boxes():
        beside(out, row, middle, wide)
        corbel(out, middle, row, wide, tall, seed=row)
        block = np.s_[row:row + tall, middle - wide // 2 - 1:middle + wide // 2 + 2]
        mine = np.zeros(out.light.shape, bool)
        mine[block] = ~np.isnan(out.light[block])
        stepped = mine & stepped_in(row, middle, wide, tall)
        out.light[stepped] = np.interp(out.light[stepped], (0.06, 0.8), FACES)
        out.ink[stepped] = 'wet'
        out.light[row, middle - wide // 2:middle + wide // 2 + 1] = LIP

    return out


def stepped_in(row, middle, wide, tall):
    """The corbel's own outline, each of its three stones set back under the last."""
    out = np.zeros((TALL, WIDE), bool)
    for inset, first, last in ((0, 0, 6), (2, 6, 12), (4, 12, tall)):
        out[row + first:row + last, middle - wide // 2 + inset:middle + wide // 2 + 1 - inset] = True

    return out


def beside(out, row, middle, wide):
    """The course it is the end of, flush with the wall: a pale upper edge, a dark joint under it."""
    x = np.arange(middle - wide // 2 - COURSE[0], middle + wide // 2 + COURSE[1])
    for line, more in ((row, 0.2), (row + 1, 0.08), (row + DEEP - 1, -0.12), (row + DEEP, -0.26)):
        stone = x[out.ink[line, x] != '']
        out.light[line, stone] = np.clip(out.light[line, stone] + more, 0.06, 0.9)


def rained():
    """Every pixel of them, on the wall's own canvas."""
    return np.logical_or.reduce([stepped_in(*box) for box in boxes()])
