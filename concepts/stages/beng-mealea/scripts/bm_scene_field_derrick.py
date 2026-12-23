"""The raiders' derrick on the library's terrace. Its mast goes down behind the windlass, between the two posts of that, to
a heel baulk on the paving, wedged and tied; a short arm at its head holds the wheel clear of it, and a stay goes back over
the cart to a peg."""
from bm_props_bits import beam, cord
from bm_props_matter import blank, lay, put
from bm_props_parts import mossed
from bm_props_shapes import lined as edged
from bm_props_shapes import stone
from bm_props_wood import board, upright
from bm_sets_cut import LINE, in_zone, lined
from bm_sets_parts import lashing, pulley

NEW = 'new_timber'

# the picture's upper left corner is `WHEEL` left of and over the pulley; its last row is the terrace's
DERRICK, WHEEL = (92, 150), (14, 18)
FOOT = DERRICK[1]
# the mast's head and its heel, the two posts of the windlass, one to each side of it, and the beam they carry
HEAD, HEEL = (21, 0), (45, 142)
POSTS = (25, 50)
SILL = 108
# where the stay is made fast, behind the cart
PEG = (86, 143)


def on_mast(row):
    share = (row - HEAD[1]) / (HEEL[1] - HEAD[1])

    return HEAD[0] + (HEEL[0] - HEAD[0]) * share


def heel(out):
    """A baulk across, a wedge to each side of the mast's foot."""
    put(out, board(25, 7, 27, base=0.44), NEW, 33, FOOT - 7)
    for x, wide in ((38, 4), (48, 4)):
        put(out, edged(board(wide + 2, 5, x, base=0.62)), NEW, x - 1, FOOT - 11)

    return out


def mast(out):
    beam(out, HEAD, HEEL, 8, NEW, 7, base=0.58, streak=0.2)
    # the beam's own shade, and the drum's, on what goes on behind them
    under = out.light[SILL + 5:FOOT - 8, 34:52]
    under[under > 0.1] = (under[under > 0.1] - 0.2).clip(0.14)
    lay(out, lashing(6), round(on_mast(134)) - 4, 132)

    return out


def windlass(out):
    """The drum its rope is wound on, between the posts, and the bar it is turned by."""
    left, top = POSTS[0] + 7, 119
    put(out, board(19, 9, 15, base=0.26), NEW, left, top)
    for x in range(left + 5, left + 14, 3):
        lay(out, lashing(9), x, top)

    beam(out, (POSTS[0] - 5, 124), (POSTS[0] + 2, 124), 3, NEW, 22, base=0.3)
    beam(out, (POSTS[0] - 6, 115), (POSTS[0] - 4, 134), 3.6, NEW, 21, base=0.36)

    return out


def frame(out):
    """The two posts on their flat stones, one of these a piece of a carved lintel, and the beam over them."""
    for i, (x, wide) in enumerate(((POSTS[0] - 3, 14), (POSTS[1] - 2, 13))):
        put(out, upright(board, 9, FOOT - 8 - SILL, 7 + i, base=(0.38, 0.56)[i]), NEW, x + (3, 2)[i], SILL)
        put(out, stone(wide, 9, 61 + i, base=0.56, wear=1), 'odd_stone' if i else 'stone', x, FOOT - 9)

    windlass(out)
    put(out, board(43, 7, 6, base=0.6), NEW, 19, SILL - 2)
    for x in POSTS:
        lay(out, lashing(8), x + 2, SILL + 2)

    return out


def head(out):
    """The arm the wheel hangs from, and what ties the mast."""
    beam(out, (28, 17), (9, 7), 4, NEW, 5, base=0.46)
    lay(out, lashing(9), round(on_mast(12)) - 3, 8)
    lay(out, pulley(), WHEEL[0] - 8, WHEEL[1] - 9)
    for row in (47, 82):
        lay(out, lashing(8), round(on_mast(row)) - 3, row)

    return out


def derrick():
    out = blank(*DERRICK)
    put(out, edged(board(4, 9, 3, base=0.6)), NEW, PEG[0] - 1, PEG[1] - 1)
    heel(out)
    mast(out)
    # nothing stands behind the block it holds, or one could not tell where that hangs: the prop is on its far side
    beam(out, (55, SILL), (on_mast(84) + 3, 84), 4, NEW, 9, base=0.26)
    mossed(frame(out), 4, 0.4, 2)
    out.light[out.light <= 0.01] = LINE

    # the rope from the drum up the mast and over the wheel, and the stay
    cord(out, (on_mast(118) - 3, 118), (17, 12))
    cord(out, (HEAD[0] + 4, 1), PEG)
    head(out)
    out.light[out.light <= 0.01] = LINE

    return in_zone(lined(out, but=('rope',)), 'field')


DERRICKS = {'field-crane': derrick}
