"""Lays walls for the Laterite Road out of whole painted stones: those of the bridge and of the things along the road, those of the
plain wall `wall-face-2` and of the dike in `road-temple`, with the dark joint of the sample between them and sandstone slabs on
all that is walked on."""
from functools import cache

import numpy as np

import pk_road_painted_stones as sample
from pk_road_painted_own import before_the_land, halves_of, off_the_key, stones_of
from pk_road_painted_stones import JOINT, KINDS, shaded, slab
from pk_wall_painted_cut import LUMA, flip, lay_on, solid
from pk_wall_painted_fitted import fitted
from pk_wall_painted_lay import SIDES, jointed
from pk_wall_painted_sheets import neighbours
from pk_wall_painted_stones import closed_in, moved

# by the letter before a stone's number: the painting and the box its stones are counted in; the first is the scene
SCENE = 's'
SHEETS = {
    's': ('road-bridge', (0, 119, 419, 212)), 'b': ('road-bridge-parts', (6, 5, 414, 93)),
    'p': ('road-bridge-parts', (136, 104, 412, 172)), 'w': ('road-way-parts', (131, 20, 284, 168)),
    'l': ('road-bridge-long', (2, 19, 268, 81)),
}
# a pixel with fewer neighbours of its own stone than the first is a splinter, an open one with as many as the second is a hole
SPLINTER, HOLE = 3, 5
# and so many columns are the least that a stone has anywhere
LEAST = 6
# the rows of the joint under a slab
UNDER = 2
# a stone at the picture's foot or right edge may reach so far out of it
ROOM = 60


@cache
def sheet_of(letter):
    piece = (before_the_land if letter == SCENE else off_the_key)(*SHEETS[letter])

    return piece, stones_of(piece)


def smoothed(mask):
    """The outline of a stone without splinters and pinholes: whatever is narrower than its worn corners goes."""
    beside = neighbours(np.pad(mask, 2), 1).sum(0)[2:-2, 2:-2] - mask
    out = closed_in(np.pad((mask & (beside >= SPLINTER)) | (beside >= HOLE), LEAST))
    for axis, least in ((1, LEAST), (0, LEAST - 2)):
        inner = np.all([np.roll(out, step, axis) for step in range(least)], 0)
        out = np.any([np.roll(inner, -step, axis) for step in range(least)], 0)

    return out[LEAST:-LEAST, LEAST:-LEAST]


def of_a_sheet(name, kind):
    piece, (number, middle) = sheet_of(name[0])
    own = number == int(name[1:])
    whole = smoothed(own)
    rows, columns = np.flatnonzero(whole.any(1)), np.flatnonzero(whole.any(0))
    box = (slice(rows[0], rows[-1] + 1), slice(columns[0], columns[-1] + 1))
    half = halves_of(piece[box][..., :3] @ LUMA, whole[box].astype(int), np.array([1.0, middle[int(name[1:])]]))

    return np.dstack([KINDS[kind][half], whole[box] * 255.0]) * whole[box][..., None]


def picked(name, kind, wider=0, higher=0):
    """`name`: a letter and a number for a stone of the sheets, else as in the sample; `-` before it: turned over."""
    bare = name.lstrip('-')
    if bare[0] not in SHEETS or not bare[1:].isdigit():
        return sample.picked(name, kind, wider, higher)
    piece = of_a_sheet(bare, kind)
    piece = fitted(piece, wider, higher) if wider or higher else piece

    return flip(piece) if name.startswith('-') else piece


def lay_stone(on, piece, column, row):
    """A stone that lies before another one has its joint all round."""
    piece = np.pad(piece, ((1, 1), (1, 1), (0, 0)))
    around = np.any([moved(solid(piece), step) for step in SIDES], 0)
    lay_on(on, np.dstack([piece[..., :3], around * 1.0]), column - 1, row - 1)
    on[on[..., 3] == 1] = 0

    return lay_on(on, piece, column - 1, row - 1)


def laid(on, stones, flags=(), shades=()):
    """`stones`: name, kind, column, row, and how much wider and higher than painted; `flags`: a slab's name, column, row, how much
    wider, and how light it is; `shades`: the lightest tone of the stones that lie out of the sun, by their place in the list."""
    most = dict(shades)
    for i, (name, kind, column, row, *longer) in enumerate(stones):
        piece = picked(name, kind, *longer)
        lay_stone(on, shaded(piece, most[i]) if i in most else piece, column, row)
    for name, column, row, *more in flags:
        bare = name.lstrip('-')
        piece = slab(int(bare) if bare.isdigit() else bare, *more)
        on[row + len(piece):row + len(piece) + UNDER, column:column + piece.shape[1]] = 0
        lay_on(on, flip(piece) if name.startswith('-') else piece, column, row)

    return on


def walled(on, closed=()):
    """Dark joints between the stones, and behind the worn edge of all that is walked on: `closed` are the boxes in which no sky is
    seen, each its left column and first row, and past its last ones."""
    on = jointed(on, JOINT)
    for left, top, past, foot in closed:
        behind = on[top:foot, left:past]
        behind[~solid(behind)] = (*JOINT[0], 255)

    return on


def built(wall):
    """A wall as the lists of the road's pieces have it: the picture's first column and row and past its last ones, its stones, its
    slabs, and where no sky is seen between them."""
    (left, top, past, foot), stones, flags, closed = wall
    on = walled(laid(np.zeros((foot + ROOM, past + ROOM, 4)), stones, flags), closed)

    return on[top:foot, left:past]
