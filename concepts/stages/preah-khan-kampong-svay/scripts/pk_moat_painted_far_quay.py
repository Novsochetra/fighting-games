"""The old quay on the last temple's side (`moat/far-quay-painted`): the wet step, the course of blocks, the three steps and the
first of the terrace, each top on its row to the pixel. It is the quay of the scene `moat-landing-own`, stone by stone: the painting's
own steps are a row or two off and its stones a few columns longer. In front of what stands in the water lies what the water shows of it.
That once more by itself (`moat/far-quay-foot`) lies over the end of the near water, and goes on along the foot of the steps to the water
in the terrace's arch.

    ~/flux3-env/bin/python pk_moat_painted_far_quay.py
"""
import numpy as np

from pk_moat_painted_keep import kept, reduced
from pk_moat_painted_own import LANDING, block, filled, glass, ragged, ringed, slab, still_near
from pk_wall_painted_cut import flip, lay_on

# the picture: the screen's row of its first, its width, and the screen's foot; its first column is offset 468
TOP, WIDE, BELOW = 152, 260, 216
COLOURS = 72
# what is walked on: from which column on, up to which, and its row
WALK = ((0, 32, 192), (32, 48, 184), (48, 96, 176), (96, 160, 184), (160, 176, 176), (176, 192, 168), (192, 208, 160), (208, 260, 152))
# the slabs: box in the scene from the lightest row of the slab's edge on, kind, column, row, so many columns wider. Each is a row
# higher than there, seven, with a joint under it
SLABS = (
    ((115, 205, 138, 211), 'umber', 0, 192, -4), ((139, 205, 151, 211), 'sand', 20, 192), ((151, 196, 173, 202), 'sand', 32, 184, -6),
    ((172, 189, 184, 195), 'umber', 48, 176), ((185, 189, 213, 195), 'sand', 61, 176, -6), ((214, 189, 228, 195), 'brown', 84, 176, -2),
    ((226, 196, 268, 202), 'sand', 96, 184, 2), ((269, 196, 287, 202), 'umber', 141, 184, 1),
    ((285, 189, 309, 195), 'sand', 160, 176, -8), ((307, 182, 330, 188), 'brown', 176, 168, -7), ((326, 175, 347, 181), 'sand', 192, 160, -5),
    ((343, 167, 358, 173), 'umber', 208, 152), ((359, 167, 391, 173), 'sand', 224, 152), ((392, 167, 404, 173), 'sand', 257, 152),
)
# the blocks, the hindmost first: box, kind, column, row, so many columns wider and rows higher, turned over. Those that the screen's
# foot cuts are others of the same quay, as the scene ends there before
BLOCKS = (
    ((153, 204, 172, 212), 'brown', 33, 192, -5), ((173, 197, 203, 212), 'umber', 49, 184, -4, 1), ((204, 197, 226, 212), 'sand', 76, 184, -3, 1),
    ((227, 204, 241, 212), 'rust', 97, 192, -1), ((242, 204, 261, 212), 'sand', 111, 192), ((262, 204, 286, 212), 'umber', 131, 192, 4),
    ((287, 197, 301, 213), 'rust', 161, 184, -1, 1), ((302, 198, 330, 213), 'sand', 175, 185, -7, 1),
    ((311, 190, 325, 197), 'brown', 176, 177), ((348, 175, 364, 184), 'umber', 209, 161, 4), ((365, 175, 380, 184), 'wine', 230, 161, 8),
    ((326, 183, 342, 198), 'rust', 191, 169, 0, 1),
    ((366, 202, 402, 217), 'umber', 185, 203, -14), ((331, 199, 364, 217), 'brown', 196, 186, 0, -1), ((343, 185, 373, 201), 'sand', 208, 171),
    ((374, 185, 393, 201), 'brown', 239, 171, -4), ((366, 202, 402, 217), 'rust', 231, 188),
    ((287, 214, 311, 226), 'brown', 161, 202, -1, 2), ((302, 198, 330, 213), 'sand', 208, 204, 3, 0, True),
    ((287, 197, 301, 213), 'umber', 240, 204, 2), ((204, 197, 226, 212), 'brown', 257, 204),
)
# what the water shows, under each stone that stands in it: columns of the scene, the column it lies on, so many columns wider
SHOWN = ((114, 138, 0, -5), (138, 152, 19, -1), (152, 173, 32, -4), (173, 204, 49, -4), (204, 226, 76, -2), (226, 241, 96, -1),
         (241, 262, 110, -1), (262, 287, 130, 5))
# its rows of the scene, from the last joint over the water on, and the screen's row of the first
ROWS, WATER = (*range(212, 226), 222, 221), 200
# the same along the foot of the steps and of the arch's pier, turned over: columns of the scene, the column it comes to, so many
# columns wider
STEPS, END = ((226, 241, 160, 0), (152, 173, 175, 0), (173, 204, 196, 4), (262, 287, 231, -4), (204, 226, 252, -4)), 270
# how much lower than before the quay the water stands on the stones there, from which column on
LINE = ((160, 1), (169, 0), (176, 1), (188, 2), (197, 1), (206, 0), (213, 1), (226, 2), (234, 1), (247, 0), (254, 1))
# how far the still water goes in ripples, row by row: from the first stone out into the sun's way over the lake, from there in before
# the stone, and in from the pier's edge. Where it hardly begins the approved screen has the end of a stroke
OUT = (1, 1, 11, 7, 7, 2, 13, 13, 9, 3, 0, 12, 6, 6, 10, 5)
IN = (0, 2, 2, 1, 4, 4, 0, 3, 1, 1, 5, 2, 0, 3, 3, 1)
LAST = (0, 0, 3, 3, 1, 5, 5, 2, 7, 7, 3, 1, 6, 6, 2, 4)


def quay():
    on = np.zeros((BELOW, WIDE, 4))
    for first, past, row in WALK:
        filled(on, first, past, row)
    for box, kind, column, row, *more in BLOCKS:
        ringed(on, block(box, kind, *more, name=LANDING), column, row)
    for first, past, row in WALK:
        on[:row, first:past] = 0
        filled(on[:row + 8], first, past, row)
    for box, kind, column, row, *more in SLABS:
        lay_on(on, slab(box, kind, *more, name=LANDING), column, row)
    for first, past, column, wider in SHOWN:
        lay_on(on, glass(first, past, ROWS, WATER, wider), column, WATER)

    return on[TOP:]


def beside_the_water(on):
    """Half way over, the first column stands alone at the edge of the screen: there is the near water in it, down from the walk."""
    row = WALK[0][2]
    on[row - TOP:, 0] = still_near(row, BELOW - row)

    return on


def at_the_steps():
    """What the water shows of the steps, as deep under the quay's own line as `LINE` says."""
    on = np.zeros((BELOW - WATER, END, 4))
    for first, past, column, wider in STEPS:
        lay_on(on, flip(glass(first, past, ROWS, WATER, wider)), column, 0)
    for (first, down), past in zip(LINE, [column for column, _ in LINE[1:]] + [END]):
        on[:down, first:past] = 0

    return on


def foot(done):
    """The quay's own water of the finished picture, with that of the steps, and ripples at both its ends."""
    on = reduced(at_the_steps(), COLOURS, done)
    on[:, :LINE[0][0]] = done[WATER - TOP:, :LINE[0][0]]
    lay_on(on, ragged(WATER, IN), 0, 0)
    lay_on(on, flip(ragged(WATER, LAST)), END - max(LAST), 0)

    return np.concatenate([flip(ragged(WATER, OUT)), on], 1)


if __name__ == '__main__':
    done = kept('far-quay-painted', beside_the_water(reduced(quay(), COLOURS)))
    kept('far-quay-foot', foot(done))
