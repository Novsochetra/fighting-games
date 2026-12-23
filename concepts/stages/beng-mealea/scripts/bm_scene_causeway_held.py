"""What the near water holds upside down: the causeway's own picture and all that stands on it, laid out as the
game does, so a reflection never tells another story than the stones. Its first column is `BEFORE` left of the
zone's wall, its last where the crossing's lake starts."""
from functools import cache

import numpy as np
from PIL import Image

from bm_save import BACKDROPS, home_of
from bm_scene_causeway_growth import BEFORE as ROAD_LEFT
from bm_scene_causeway_road import road, with_lee

BEFORE, AFTER = 300, 1156
WIDE, TALL = BEFORE + AFTER, 216
LINE = 195
# (picture, its middle, the rise its foot stands on)
STANDING = (
    ('dress/moat-spirit-house', -102, 0), ('dress/moat-hood-great', 66, 24), ('dress/moat-rail-right', 119, 24),
    ('decks/lookout-64', 196, 8), ('dress/moat-hide-sledge', 276, 24), ('decks/moat-column', 399, -20), ('decks/moat-float', 367, -20),
    ('decks/moat-fallen', 456, 40), ('decks/moat-gate', 556, 40), ('decks/moat-drum', 645, 40), ('dress/moat-hood-right', 684, 24),
    ('dress/moat-finial', 700, 16), ('dress/moat-hearth-0', 794, 16), ('decks/moat-crown', 852, 33),
    ('dress/moat-hide-bamboo', 892, -8),
    ('dress/moat-gong-stand-0', 1055, 0), ('decks/moat-mooring', 1035, 0), ('dress/moat-hide-lintel', 1100, 0),
)
# where the bank and the stair stand: nearer to the viewer than the columns, so lower on the screen
NEAR_LINE, NEAR_END = 203, 53
# the two blocks in the water before them, from, to and their own waterline
LOOSE = ((24, 42, 207), (47, 59, 209))
# the floor that lies under the moat in the gate house's vaults, from and to, and the row its slabs go out of sight
SUNK, UNDER, SHELVES = (533, 597), 207, 5
# the camp's quay stands nearer than the columns too, and from its bay on one sees in under the slabs and the boards,
# down to one waterline all the way: from, and the line
QUAY, LOW = (799, 201), (826, 204)


@cache
def over(lee=True):
    """All that stands over the water; without the `lee`, only what stands in it."""
    out = Image.new('RGBA', (WIDE, TALL))
    for name, middle, rise in STANDING:
        picture = Image.open(home_of(BACKDROPS / f'{name}.png')).convert('RGBA')
        out.alpha_composite(picture, (BEFORE + middle - picture.width // 2, max(0, 184 - rise - picture.height)))

    out.alpha_composite(with_lee() if lee else road(), (BEFORE - ROAD_LEFT, 0))

    return np.asarray(out)


@cache
def shore():
    """The row the water's edge lies on: level along the bank and the stair, level behind them, and round each
    loose block as it stands out of the moat."""
    x = np.arange(WIDE) - BEFORE
    out = np.where(x < NEAR_END, NEAR_LINE, LINE)
    for left, right, line in LOOSE:
        inside = (x >= left) & (x < right)
        out[inside] = line
        out[(x == left) | (x == right - 1)] = line - 1

    for left, line in (QUAY, LOW):
        out[x >= left] = line

    # over it the moat is clear: one sees through it to the slabs, and it deepens at both their ends
    inward = np.minimum(x - SUNK[0], SUNK[1] - 1 - x)
    out = np.where(inward >= 0, np.minimum(UNDER, LINE + 1 + inward * (UNDER - LINE) // SHELVES), out)

    return out
