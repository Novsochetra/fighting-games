"""What one sees in the split of the tower: back wall, beam and pedestal out of ChatGPT's first scene, as they are painted
(`split-cell`), and the pedestal alone, which stands before the halves' feet (`split-seat`). `pk_hall_painted_tower.py` saves
them. Columns and rows are those of the screen."""
import numpy as np

from pk_hall_painted_keep import SCREEN
from pk_wall_painted_cut import LUMA, cut, lay_on, solid, there_and_back

# the scene it is whole on, and how many rows lower it lies on the screen
LIT, LOWER, INSIDE = 'gal-scene', 6, (224, 88, 268, 190)
# where its inner walls begin and end, (row, column) of that painting: what is outside of them is its gold edges
INNER_WEST = ((88, 236), (99, 237), (103, 237), (104, 235), (117, 235), (118, 234), (120, 234), (121, 232), (135, 232), (136, 231), (147, 231),
              (148, 229), (158, 229), (159, 228), (165, 228), (166, 227), (190, 227))
INNER_EAST = ((88, 257), (90, 258), (95, 257), (99, 257), (100, 256), (104, 256), (105, 258), (109, 260), (120, 261), (136, 262),
              (165, 263), (166, 264), (190, 264))
# with so much more red than blue it is light and no wall
LIGHT = 88
# the walls go up behind the mouldings: so many rows more, there and back
HIGHER, WALL_ROWS = 17, 10
# its sky is open down to the hill: the columns between the inner walls, the light a sky has and the beam has not, the row no sky
# goes past. The hill goes up to the row the far court begins on
SKY, SKY_LIGHT, HILL, HILL_TOP = (238, 254), (112, 172), 113, 106
# the beam comes round the corner of the right moulding: its first rows in the painting go on up to it, there and back, one column to
# the right in so many rows, and its last ones are only some of its light: (rows of the screen, columns, how much)
BEAM, BEAM_LIGHT = (103, 108, 253, 257), 120
TIP, TIP_LEAN = ((104, 108, 0.9), (100, 104, 0.7), (96, 100, 0.48), (93, 96, 0.28)), 4.7
# the pedestal: its rows, and the first and last column of each part of it, from its row on
SEAT_ROWS = (169, 190)
SEAT = ((169, 231, 259), (170, 229, 261), (174, 230, 261), (176, 231, 260), (181, 229, 261), (183, 228, 261), (185, 227, 264))
SEAT_FOOT = 200


def outward(piece, edge, step):
    """The dark of an inner wall goes on behind the half, which stands farther out: each row takes the pixel at the wall's edge,
    or if that is lit the one of the row above."""
    dark = piece[0, edge[0] - step].copy()
    for row, column in enumerate(edge):
        inner = [at for at in (column, column - step) if piece[row, at, 0] - piece[row, at, 2] < LIGHT]
        dark = piece[row, inner[0]].copy() if inner else dark
        piece[row, (inner[0] if inner else column) + step::step] = dark

    return piece


def inside():
    """The split as `gal-scene` has it, back wall, beam and pedestal in one, without its own gold edges."""
    x0, y0, _x1, y1 = INSIDE
    first, past = (np.interp(np.arange(y0, y1), *zip(*line)).astype(int) - x0 for line in (INNER_WEST, INNER_EAST))

    return outward(outward(cut(LIT, INSIDE), first, -1), past - 1, 1)


def with_its_tip(on):
    """The beam up to the corner it comes round."""
    top, past, left, right = BEAM
    beam = cut(LIT, (left, top, right, past))
    lit = (beam[..., :3] @ LUMA > BEAM_LIGHT) & (beam[..., 0] - beam[..., 2] > LIGHT)
    first = top + LOWER
    for begins, ends, share in TIP:
        for row in range(begins, ends):
            source = there_and_back(past - top, first - TIP[-1][0])[first - 1 - row]
            for column in np.flatnonzero(lit[source]):
                at = left + column + round((first - row) / TIP_LEAN)
                under = on[row, at, :3] if on[row, at, 3] else on[row, at + 2, :3]
                on[row, at] = (*(under + (beam[source, column, :3] - under) * share), 255)

    return on


def cell():
    """What stands in the split, open to the evening over the far hill."""
    piece, (x0, y0, _x1, _y1) = inside(), INSIDE
    first, past = SKY[0] - x0, SKY[1] - x0
    light = piece[..., :3] @ LUMA
    sky = np.zeros(light.shape, bool)
    between = light[:HILL - y0, first:past]
    sky[:HILL - y0, first:past] = (between > SKY_LIGHT[0]) & (between < SKY_LIGHT[1])
    sky[:WALL_ROWS, first + 1:past - 1] = True
    piece[sky] = 0
    for column in np.flatnonzero(sky[HILL_TOP - y0]):
        top = np.flatnonzero(solid(piece)[HILL_TOP - y0:, column])[0]
        piece[HILL_TOP - y0:HILL_TOP - y0 + top, column] = piece[HILL_TOP - y0 + top, column]
    above = piece[there_and_back(WALL_ROWS, HIGHER)[::-1]]

    return with_its_tip(lay_on(lay_on(np.zeros(SCREEN), piece, x0, y0 + LOWER), above, x0, y0 + LOWER - HIGHER))


def seat():
    """The pedestal alone, and its lowest rows once more down into the water."""
    first, past = SEAT_ROWS
    piece = cut(LIT, (INSIDE[0], first, INSIDE[2], past))
    for row in range(first, past):
        left, right = [ends[1:] for ends in SEAT if ends[0] <= row][-1]
        piece[row - first, :left - INSIDE[0]] = piece[row - first, right - INSIDE[0]:] = 0
    on = lay_on(np.zeros(SCREEN), piece, INSIDE[0], first + LOWER)
    foot = past + LOWER
    on[foot:SEAT_FOOT] = on[foot - 2:foot - 2 - SEAT_FOOT + foot:-1]

    return on
