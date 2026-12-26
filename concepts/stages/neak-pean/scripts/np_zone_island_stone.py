"""The Island's stone, whole over the road's tiles: the paving on its two arches and the gate's lower kerb with
its sunk steps, as np_zone_island_masonry.py puts them together; behind their arches the lake's floor
(`i-deep`), one picture from side to side. `island-waterline.png` is what lies behind the stone,
`dress/is-joins.png` the stone and the great tree's roots over it. Columns are screen columns; both
pieces start on `TOP`.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_island_stone.py
"""
import numpy as np
from PIL import ImageOps

from np_art import graded, pieces, save
from np_settle import settled
from np_zone_island_kit import TALL, blank, flipped, lay, picture_of, reworked, values_of
from np_zone_island_masonry import STAIR_LEFT, kerb, paving
from np_zone_island_tree import roots

WIDE, TOP, WATER = 384, 136, 168
# where feet stand on the kerb: its top row
KERB_TOP = 152
# how far a shake moves the camera, with one to spare
SHAKES = 4
# the painting of the lake's floor at the size that lays it from the water's line to the screen's foot, and its
# lengths: which of its two pictures, its first column and where on the screen that lies. They meet behind the
# piers, and there the upright sides of the sunk stair and of the blocks are too; each next one lies over the last
DEEP_WIDE = 256
DEEP = [(0, 51, 0), (0, 62, 200), (1, 79, 262)]
CLEAR = (0.94, 0.98, 1.1)
# (first column, last, the row it stands on): what the noon throws a short shade under
STANDING = [(0, 28, 136), (172, 200, 136), (304, 384, 153)]
CONTACT = (0.5, 0.72, 0.84)
# the torn stair under the lake's line, in the piece's own rows and columns: what of it is lighter than this
# goes one step down among its own colours, less and less of it on the way to the ring of the kerb's arch
STAIR = (slice(WATER + 1 - TOP, None), slice(228, 290))
LIT, LEFT_LIT, FADES = 130, 215, 20
DIM = 0.82


def floor():
    """The clear water behind the arches down to the stones on the lake's floor."""
    strips = [graded(one, CLEAR) for one in pieces(reworked('i-deep', DEEP_WIDE, 32), gap=0, rows=True) if one.width > 200]
    strips[1] = flipped(strips[1])
    out = blank(WIDE)
    for which, column, left in DEEP:
        strip = strips[which]
        lay(out, strip.crop((column, 0, strip.width, strip.height)), left, TALL)

    return out


def shaded(stone):
    """The dark line and the short shade under what stands on the paving, as the stone's own colour."""
    values = values_of(stone)
    for left, right, row in STANDING:
        for down, share in enumerate(CONTACT):
            values[row + down, left:right, :3] *= share

    return picture_of(values)


def stone():
    out = blank(WIDE)
    out.alpha_composite(paving(), (0, TOP))
    out.alpha_composite(kerb().crop((0, 0, WIDE - STAIR_LEFT, TALL - KERB_TOP)), (STAIR_LEFT, KERB_TOP))

    return shaded(out)


def joins():
    out = stone()
    out.alpha_composite(roots())

    return out


def drowned(piece):
    values = values_of(piece)
    stair = values[STAIR]
    light = stair[..., :3] @ np.array([0.3, 0.59, 0.11])
    columns = np.arange(stair.shape[1])
    share = np.clip((columns - stair.shape[1] + FADES) / FADES, 0, 1)
    is_lit = (stair[..., 3] > 0) & (light > LIT + (LEFT_LIT - LIT) * share)
    own = np.unique(stair[stair[..., 3] > 0][:, :3], axis=0)
    wanted = stair[is_lit][:, :3] * DIM
    stair[is_lit, :3] = own[((wanted[:, None] - own[None]) ** 2).sum(axis=2).argmin(axis=1)]

    return picture_of(values)


def edge(layers, columns):
    """The stone turned back on itself past the screen's side: what a shake of the camera bares there."""
    whole = layers[0].copy()
    whole.alpha_composite(layers[1])

    return ImageOps.mirror(whole.crop((columns[0], 0, columns[1], whole.height)))


def build():
    layers = [one.crop((0, TOP, WIDE, TALL)) for one in (floor(), settled(joins(), 0.018))]
    layers[1] = drowned(layers[1])
    save(layers[0], 'island-waterline.png')
    save(layers[1], 'dress/is-joins.png')
    save(edge(layers, (0, SHAKES)), 'dress/is-edge-left.png')
    save(edge(layers, (WIDE - SHAKES, WIDE)), 'dress/is-edge-right.png')


if __name__ == '__main__':
    build()
