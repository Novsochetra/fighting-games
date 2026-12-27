"""Cuts the door with its fig out of the scene `gal-court`: the crown off its dark sky by colour, as no sky is as green as it is
blue, and the frame by the edges of its stones, as the light in the door has the colours of the stone. The roots that hang in the
door are those of the sheet, which stand free of the light."""
import numpy as np

from pk_sheet import keyed
from pk_wall_painted_cut import LUMA, lay_on, painting
from pk_wall_painted_stones import moved, parts

SCENE, SHEET = 'gal-court', 'gal-court-parts'
# the row of the court's stones, under the feet of the door
HIGH, WIDE = 138, 384
# a pixel of the sky is hardly greener than it is blue; so far down the crown stands before the dark sky
SKY, HORIZON = 3, 83
# each: (from this row on, first column), then (from this row on, past the last), then its first row and the one past its last
FRAME = {
    'lintel': (((43, 139), (44, 114), (45, 113), (46, 112), (47, 111), (64, 112)), ((43, 151), (44, 152), (45, 157), (46, 206)), 43, 66),
    'worn edge': (((44, 161),), ((44, 204),), 44, 46),
    'soffit': (((66, 113),), ((66, 205),), 66, 69),
    'its foot': (((69, 137),), ((69, 177),), 69, 70),
    'left post': (((66, 112), (73, 114), (78, 115), (125, 114), (126, 113), (132, 112)), ((66, 137), (75, 136), (81, 135), (132, 136)), 66, HIGH),
    'right post': (((66, 177), (82, 178), (132, 177), (134, 176), (135, 175), (136, 174), (137, 173)), ((66, 206),), 66, HIGH),
}
# the soffit is one row deeper there, or the sun in the door shows as a bright line under it: that row, its columns
DEEPER = (69, slice(137, 177))
# where the trunk ends at the right: before the burning sky, and over the hollow of the fallen gable
TRUNK = ((83, 215), (92, 215), (95, 214), (96, 213), (117, 213), (122, 215), (126, 218), (130, 222), (134, 228), (137, 231))
TRUNK_FIRST = 198
# what the bark leaves free of the lintel and of the post under it, as the clouds
STONE_LEFT = ((0, 44, 190, 83), (190, 66, 202, 73), (190, 73, 199, 79), (190, 79, 198, 83))
# clouds as brown as bark, each: first column, first row, past the last
CLOUDS = ((219, 60, WIDE, 83), (222, 48, WIDE, 60), (216, 77, WIDE, 83), (215, 80, WIDE, 83))
# under the great bough the next one begins as dark as the sky
BOUGH = (240, 25, 254, 31)
# the roots that hang free: their boxes on the sheet, so many columns and rows from their place here, and for how many rows each is
# a pixel thicker, as a root is where it comes out of the great one: where both begin, the long one, the short one
HANGING, HANGS = (((56, 68, 68, 80), 12), ((56, 80, 63, 108), 12), ((63, 80, 68, 95), 5)), (107, 1)
# from these rows down they hang one more column to the right, and a shred of the long one is left out, or they would hang before the
# sun in the door
FURTHER, SHREDS = (84, 93), np.s_[93:100, :167]
# above this row the key took the bark of both: rows of it from below, (row, first column) as they hang here, lie there in turn, two
# pixels thick, from the end of the great root over the lintel down: from which row on, first column
STEM_TO, STEM, STEM_ROWS = 76, ((65, 172), (69, 173)), ((77, 172), (78, 171), (79, 170))
# shreds that hang on nothing: under the great bough, the tip of a root whose middle the key took, and a twig as short as thick
LOOSE = ((236, 28, 246, 32), (173, 92, 174, 99), (163, 94, 166, 99))
# a crack in the trunk, as dark as the sky behind it
CRACK = (212, 61, 215, 64)
# as much blue to red is bark, less is stone; it is asked from this column on, and from another one under this row
BARK, BARK_LOW, FROM, LOW_FROM, LOW = 0.355, 0.375, 183, 170, 57
POST = ((66, 79, 113, 202), (79, 125, 113, 198))
SHRED = 25


def edge(steps):
    out = np.zeros(HIGH, int)
    for row, column in steps:
        out[row:] = column

    return out[:, None]


def inside(box):
    x0, y0, x1, y1 = box
    out = np.zeros((HIGH, WIDE), bool)
    out[y0:y1, x0:x1] = True

    return out


def between(first, past, top, bottom):
    columns = np.arange(WIDE)

    return (columns >= edge(first)) & (columns < edge(past)) & inside((0, top, WIDE, bottom))


def crown_of(art):
    green = art[..., 1] - art[..., 2]
    found = (green > SKY) & inside((0, 0, WIDE, HORIZON)) | (green > 0) & inside(BOUGH) & (art @ LUMA < 45)
    for box in (*CLOUDS, *STONE_LEFT):
        found &= ~inside(box)
    names = parts(found | inside(CRACK))
    kept, counts = np.unique(names[names > 0], return_counts=True)

    return np.isin(names, kept[counts > SHRED])


def trunk():
    rows, columns = zip(*TRUNK)
    past = np.interp(np.arange(HIGH), rows, columns).round()[:, None]

    return (np.arange(WIDE) < past) & inside((TRUNK_FIRST, HORIZON, WIDE, HIGH))


def bark_in(art):
    """Bark is greyer than any stone of the door."""
    blue = art[..., 2] / np.maximum(art[..., 0], 1)
    blue = np.mean([moved(blue, (y, x)) for y in (-1, 0, 1) for x in (-1, 0, 1)], 0)
    found = (blue > BARK) & inside((FROM, 44, WIDE, HIGH)) | (blue > BARK_LOW) & inside((LOW_FROM, LOW, WIDE, HIGH))
    for top, bottom, first, past in POST:
        found &= ~inside((first, top, past, bottom))

    return found


def hanging():
    on = np.zeros((HIGH, WIDE, 4))
    for (x0, y0, x1, y1), thick in HANGING:
        root = keyed(painting(SHEET)[y0:y1, x0:x1])
        lay_on(on, root[:thick], x0 + HANGS[0] + 1, y0 + HANGS[1])
        lay_on(on, root, x0 + HANGS[0], y0 + HANGS[1])

    on[:STEM_TO], stem = 0, np.zeros((HIGH, WIDE), bool)
    for (top, first), past in zip(STEM, [*(row for row, _first in STEM[1:]), STEM_TO]):
        for row in range(top, past):
            source, column = STEM_ROWS[row % len(STEM_ROWS)]
            on[row, first:first + 2] = on[source, column:column + 2]
            stem[row, first:first + 2] = True

    for row in FURTHER:
        on[row:] = np.roll(on[row:], 1, 1)
    on[SHREDS] = 0

    return on, stem


def door():
    """The picture, what of it is stone, and what is the tree."""
    art, (row, columns) = painting(SCENE)[:HIGH].copy(), DEEPER
    art[row, columns] = art[row - 1, columns]
    frame = np.any([between(*piece) for piece in FRAME.values()], 0)
    loose = np.any([inside(box) for box in LOOSE], 0)
    tree = (crown_of(art) | trunk() | frame & bark_in(art)) & ~loose

    free, stem = hanging()
    free[(frame | tree) & ~stem] = 0
    own = free[..., 3] > 0
    art[own] = free[own, :3]

    return art, frame & ~tree & ~own, tree | own
