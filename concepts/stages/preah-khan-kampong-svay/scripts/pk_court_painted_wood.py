"""The two woods behind the Garuda Court: the near one with its high tree in the gap beside the rest house (`court/far-fields`), out of
`court-scene`, and the one far behind it (`court/far-wood`), which stands at the foot of the hole in the wall as it is painted there:
the edge of the wood in `wall-far-3`, in the colours that the hole has.

    ~/flux3-env/bin/python pk_court_painted_wood.py
"""
import numpy as np

from pk_court_painted_cut import SCENE, of_the_scene, screen
from pk_court_painted_save import kept
from pk_wall_painted_cut import LUMA, flip, lay_on, painting, solid

# the near wood and the haze at its feet: its box, how much of its left the scene's stump hides from a row of it on, and what is as
# light is the sky
TREES, STUMP, SKY = (253, 118, 277, 184), (10, 16), 178
# from this row on the painting has the haze only in these columns, and it is one colour a row
HAZE_FROM, HAZE = 22, slice(9, 13)
# where the box is laid on the screen, and beside it, behind the wall's end and the house, its low wood goes on: columns of the box,
# turned over or not, and the screen's
LAID = 256
BESIDE = ((0, 5, True, 251), (20, 24, True, 247), (0, 5, False, 242), (20, 24, False, 238), (17, 24, True, 280), (17, 24, False, 287))
# the far one: the stretches of that edge with no tower in them, its rows, and how light red is that is still wood
FAR, STRETCHES, CREST, WOOD_RED = 'wall-far-3', ((3, 100), (116, 147), (165, 228), (285, 316)), (125, 140), 218
# how many rows higher it stands here, and the screen's first column of it
HIGHER, FIRST = 8, 162
# from the first row with so many columns of it on, the near wood stands whole
NEAR_WOOD = 40
# the columns of the hole's two legs, and the rows in which the painting has the wood there
LEGS, HOLE_ROWS = (179, 180, 181, 182, 193, 194, 195, 196, 197), (130, 149)


def trees():
    """Every row of haze has the colour it is painted with."""
    piece, on = of_the_scene(TREES), screen()
    hidden, below = STUMP
    piece[below:, :hidden] = flip(piece[below:, hidden:2 * hidden])
    piece[HAZE_FROM:] = np.median(piece[HAZE_FROM:, HAZE], 1)[:, None]
    piece[np.logical_and.accumulate(piece[..., :3] @ LUMA > SKY, 0)] = 0
    for left, past, turned, column in ((0, piece.shape[1], False, LAID), *BESIDE):
        lay_on(on, flip(piece[:, left:past]) if turned else piece[:, left:past], column, TREES[1])

    return on


def edge():
    """The far wood's edge as it is painted, without its towers: how much lighter or darker each pixel is than its row."""
    top, foot = CREST
    art = np.concatenate([painting(FAR)[top:foot, left:past] for left, past in STRETCHES], 1)
    wood = np.logical_or.accumulate(art[..., 0] < WOOD_RED, 0)
    row = np.array([np.median(line[own], 0) if own.any() else np.zeros(3) for line, own in zip(art, wood)])

    return art - row[:, None], wood


def as_in_the_hole(rows):
    return np.median(painting(SCENE)[np.maximum(rows, HOLE_ROWS[0])][:, LEGS], 1)


def as_in_the_gap(rows):
    """The far wood once it is calm: over the clear evening the colours of the hole are no wood any more."""
    near = trees()
    whole = np.flatnonzero(solid(near)[:, FIRST:].sum(1) >= NEAR_WOOD)[0]

    return np.array([np.median(line[solid(line)], 0)[:3] for line in near[np.maximum(rows, whole)]])


def far_wood(coloured=as_in_the_hole):
    grain, wood = edge()
    top, foot = CREST[0] - HIGHER, HOLE_ROWS[1]
    colours = coloured(np.arange(top, foot))

    on = np.zeros((screen().shape[0], FIRST + wood.shape[1], 4))
    on[top:foot, FIRST:, :3] = colours[:, None]
    on[top:foot, FIRST:, 3] = 255
    on[top:top + len(wood), FIRST:, :3] += grain
    on[top:top + len(wood), FIRST:][~wood] = 0

    return on


if __name__ == '__main__':
    kept('far-fields', trees(), 32, anchor='left', tall=True)
    kept('far-wood', far_wood(), 32, anchor='left', tall=True)
