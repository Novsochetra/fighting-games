"""The one doorway in the high wall of the fall, blocked long ago: the door frame of `wall-things-2`, the pediment of
`wall-things-left` over it, and whole stones of the plain wall in it, under it and between its capitals, where the painting has a
scroll that looks like letters. It stands in the band of light."""
import numpy as np

from pk_hall_painted_fall_lay import JOINT, bare, lay, single
from pk_hall_painted_fall_stones import KINDS, LIGHT, STONE, lightness
from pk_wall_painted_cut import keyed, solid
from pk_wall_painted_stones import grown

# its first column and row in the hall, and its size
COLUMN, ROW, WIDE, HIGH = 232, 184, 68, 127
# (painting, box, first column, first row, its stones: the first columns and rows of each, the last one that holds counts)
PARTS = (
    ('wall-things-left', (100, 8, 133, 46), 3, 2, ((0, 0),)),
    ('wall-things-left', (133, 8, 165, 46), 34, 2, ((0, 0),)),
    ('wall-things-2', (10, 39, 69, 111), 4, 38, ((0, 0), (0, 21), (30, 21))),
)
# the stones it is filled with, (number, kind, column, row, columns wider, rows higher), and the long one it stands on
INSIDE = ((43, 'umber', 23, 60, -1, 0), (28, 'brown', 37, 60, 0, 0), (71, 'umber', 23, 74, -1, -3), (26, 'brown', 23, 90, 2, 0))
SILL = (21, 'umber', 5, 109, -12, -8)
# the one in the place of the scroll, two dark rows under the lintel, how much of the carved stones' light it has there, and that
# place
LINTEL, UNDER_IT, SCROLL = (38, 'brown', 20, 48, -2, -5), 0.5, np.s_[46:61, 21:46]
# half shade, and that of the carved stones, which are dark with age; the stones inside stand further back, darkest under the
# lintel and beside the post the light comes over
SHADE, CARVED, CALM, BACK, UNDER, SIDE = 27, 21.5, 0.95, 0.6, (61, 76), (42, 47)
# right under it no stone is seen at all
DARKEST = np.s_[59:61, 22:48]
NUMBERED, OPENING = 900, np.s_[59:109, 22:48]
# what is left of a stone behind it is none when it is no more than so many pixels
SCRAP = 60


def frame():
    """The carved stones in the half shade, with nothing round them."""
    out, there = bare(HIGH, WIDE), np.zeros((HIGH, WIDE), bool)
    for part, (source, box, column, row, stones) in enumerate(PARTS):
        piece = keyed(source, box)
        own, high, wide = solid(piece), *piece.shape[:2]
        light = lightness(piece[..., :3])
        light = CARVED * (light / np.median(light[own])) ** CALM
        numbers = np.zeros((high, wide))
        for at, (left, top) in enumerate(stones):
            numbers[top:, left:] = NUMBERED + part * 10 + at
        at = np.s_[row:row + high, column:column + wide]
        out[at][own] = np.stack([light, np.full_like(light, KINDS.index('brown')), numbers], -1)[own]
        there[at] |= own

    return out, there


def door():
    """The whole of it, and where it is, with the dark joint round it."""
    out = bare(HIGH, WIDE)
    for number, kind, column, row, *longer in INSIDE:
        lay(out, single(number, kind, SHADE * BACK, *longer), column, row)
    rows, columns = np.ogrid[:HIGH, :WIDE]
    out[..., LIGHT] *= np.interp(rows, UNDER, (0.5, 1)) * np.interp(columns, SIDE, (1, 0.6))
    out[DARKEST] = (JOINT, 0, 0)

    front, there = frame()
    out[there] = front[there]
    out[SCROLL] = (JOINT * UNDER_IT, 0, 0)
    for (number, kind, column, row, *longer), light in ((SILL, SHADE), (LINTEL, CARVED * UNDER_IT)):
        lay(out, single(number, kind, light, *longer), column, row)
    names = out[..., STONE]
    whole = there | (names > 0)
    whole[OPENING] = True
    around = grown(whole, 2)
    out[around & ~whole] = (JOINT, 0, 0)

    return out, around


def with_the_door(layer, first):
    """`first`: the row of the hall this layer's own first one is."""
    out, (piece, there) = layer.copy(), door()
    at = np.s_[ROW - first:ROW - first + HIGH, COLUMN:COLUMN + WIDE]
    behind = np.unique(out[at][..., STONE][there])
    out[at][there] = piece[there]
    for name in behind[behind > 0]:
        left = out[..., STONE] == name
        if left.sum() < SCRAP:
            out[left] = (JOINT, 0, 0)

    return out
