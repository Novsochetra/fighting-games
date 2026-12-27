"""Takes whole stones and courses out of the paintings of the landing with the light they are painted in, brought down to the evening
of the way down (`_fall_foot`), and lays them on one tall layer: its first rows are the last of the way down, and the hall begins
under them, so that a stone may lie across the row where the two pictures meet."""
from functools import cache

import numpy as np

from pk_hall_painted_fall_foot import PAINTED, SEEN
from pk_hall_painted_fall_light import coloured
from pk_hall_painted_fall_stones import KINDS, KIND, LIGHT, STONE, picture_of
from pk_hall_painted_west_find import KEY, found
from pk_hall_painted_west_stones import AIR, JOINT, SOURCES, TOP
from pk_wall_painted_cut import painting
from pk_wall_painted_fitted import fitted
from pk_wall_painted_lay import SIDES
from pk_wall_painted_stones import moved

# so many rows of the way down are on the layer, over the hall's first
OVER, WIDE, HIGH = 124, 384, 216
FIRST = TOP - OVER
# a joint no stone's number belongs to, and how far apart the numbers of two pieces are
NOBODYS, APART = -1, 1000


def tall():
    return np.zeros((OVER + HIGH, WIDE, 3))


@cache
def scene(letter):
    """The whole painting in the evening's light, where it is no key, and the number of the stone of each pixel."""
    art, (names, _light) = painting(SOURCES[letter]), found(SOURCES[letter])
    layer = picture_of(art, names, 24)
    layer[..., LIGHT] = np.interp(layer[..., LIGHT], PAINTED, SEEN)

    return layer, np.minimum(art[..., 0], art[..., 2]) - art[..., 1] <= KEY, names


def taken(letter, box, only=False, rows=()):
    """What a box holds, with where it is for a fourth channel. `only`: no more than its stones. `rows`: from each row on the
    first columns and those past the last that belong to it, one pair or more."""
    x0, y0, x1, y1 = box
    layer, there, names = (part[y0:y1, x0:x1] for part in scene(letter))
    here = there & (names > 0) if only else there.copy()
    columns = np.arange(x0, x1)
    for (first, *ends), past in zip(rows, [*(row for row, *_ends in rows[1:]), y1]):
        inside = np.any([(columns >= start) & (columns < end) for start, end in zip(ends[::2], ends[1::2])], 0)
        here[max(first - y0, 0):max(past - y0, 0), ~inside] = False
    if rows:
        here[:max(rows[0][0] - y0, 0)] = False

    return np.dstack([layer, here * 255.0])


def numbered(on, piece):
    """No stone has the number of another one."""
    base = (int(np.abs(on[..., STONE]).max()) // APART + 1) * APART
    out = piece.copy()
    out[..., STONE] = np.where(piece[..., STONE] > 0, 1, -1) * (base + np.abs(piece[..., STONE]) % APART)

    return out


def put(on, piece, column, row, kind=None, light=1, wider=0, higher=0, turned=False, shade=None):
    """`row`: the hall's. A stone lies over what is there, a joint only over another joint; but with a `shade` all of the piece is
    nearer, and that much light is left on what lies round it."""
    piece = numbered(on, piece)
    piece[..., LIGHT] *= light
    if kind:
        piece[..., KIND] = KINDS.index(kind)
    piece = fitted(piece, wider, higher) if wider or higher else piece
    piece = piece[:, ::-1] if turned else piece

    there, row = np.zeros((*on.shape[:2], 4)), row + OVER
    high, wide = piece.shape[:2]
    y0, x0, y1, x1 = max(row, 0), max(column, 0), min(row + high, len(on)), min(column + wide, on.shape[1])
    there[y0:y1, x0:x1] = piece[y0 - row:y1 - row, x0 - column:x1 - column]
    own = there[..., 3] > 0
    if shade is None:
        own &= (there[..., STONE] > 0) | (on[..., STONE] <= AIR)
    else:
        beside = np.any([moved(own, step) for step in SIDES], 0) & ~own & (on[..., STONE] != AIR)
        on[beside, LIGHT] = np.maximum(on[beside, LIGHT] * shade, JOINT)
    on[own] = there[own][:, :3]

    return on


def by(on, letter, across, down, *boxes, **how):
    """Boxes that are moved together."""
    for box in boxes:
        put(on, taken(letter, box), box[0] + across, box[1] + down, **how)

    return on


def dark(on, *boxes):
    """No air is in these boxes, (first column, first row, past the last ones), but the joint between stones."""
    for x0, y0, x1, y1 in boxes:
        part = on[y0 + OVER:y1 + OVER, x0:x1]
        part[part[..., STONE] == AIR] = (JOINT, 0, NOBODYS)

    return on


def stone_of(layer, name, rim=2):
    """One stone of the way down with the joint round it, and its first column and row there."""
    own = np.abs(layer[..., STONE]) == name
    rows, columns = np.nonzero(own & (layer[..., STONE] > 0))
    y0, x0 = max(rows.min() - rim, 0), max(columns.min() - rim, 0)
    box = np.s_[y0:rows.max() + 1 + rim, x0:columns.max() + 1 + rim]

    return np.dstack([layer[box], own[box] * 255.0]), x0, y0


def in_colours(on, first=FIRST):
    """`first`: which row of the way down its own first one is."""
    out = coloured(on, first)
    out[on[..., STONE] == AIR, 3] = 0

    return out
