"""The stones that fall in the Passages and the ones the Ap lifts and drops: whole, and the pieces each
leaves; and the one that roots hold, which stays where it lands as a step."""
import numpy as np

from bm_props_bits import beam
from bm_props_chips import strewn
from bm_props_matter import blank, cropped, lay, put
from bm_props_parts import petals
from bm_props_roof import cracked, torn_edge
from bm_props_shapes import stone
from bm_props_worn import bitten, chipped, overgrown, shouldered, stained, sunlit


def corbel():
    """A vault stone, its steps under it as they hung over the room, its top a raw break."""
    out = blank(28, 24)
    for i, (wide, top, tall) in enumerate(((11, 17, 7), (17, 12, 6), (23, 6, 7), (28, 0, 7))):
        put(out, stone(wide, tall, 90 + i, base=0.46 + 0.04 * i, wear=i // 2), 'stone', 0, top)
        # one stone cut in steps, so no joint runs through behind them
        out.light[top + tall - 1, 1:wide - 7] = 0.3 + 0.05 * i

    out.light[23, 1:10] = 0.0
    x = np.arange(28)
    bitten(out, np.arange(24)[:, None] < np.interp(x, (0, 4, 8, 13, 17, 22, 27), (3, 1, 2, 0, 1, 1, 4))[None])
    chipped(out, (0, 23, 3), seed=3)
    stained(out, 6, 5, 13, 4)

    return overgrown(sunlit(out, 4, 0.4), (3, 8), (4, 5), 5)


def squared():
    out = put(blank(28, 23), stone(28, 23, 95, base=0.56, wear=4), 'odd_stone')
    chipped(cracked(out, ((19, 1, 9),), 4), (27, 22, 5), (0, 0, 3), seed=6)
    stained(stained(out, 5, 3, 13, 5), 14, 2, 8, 6, 2)

    return shouldered(sunlit(out, 3), 2, 10, 6, deep=2)


def lotus():
    """A block off a cornice, a row of petals between its fillets."""
    out = blank(28, 25)
    lay(out, petals(28, 97), 0, 7)
    put(out, stone(28, 8, 98, base=0.6, wear=0), 'stone', 0, 0)
    put(out, stone(28, 9, 99, base=0.5, wear=1), 'stone', 0, 16)
    chipped(cracked(out, ((8, 17, 7),), 6), (27, 0, 6), (0, 24, 4), seed=8)
    stained(out, 17, 7, 13, 5)

    return shouldered(sunlit(out, 7), 0, 9, 8, deep=2)


def halves(whole, tilt, wedges, crumbs, inks=('stone',)):
    """A stone in two on the ground, the right half slid lower, chips about."""
    out = blank(44, 16)
    middle, foot = whole.width // 2, whole.height
    y, x = np.mgrid[0:whole.height, 0:whole.width]
    line = middle + np.sin(y * 0.9) * 1.6
    for part, left, sink in ((x < line, 3, 0), (x >= line, 11, tilt)):
        piece = blank(whole.width, whole.height)
        piece.light = np.where(part, whole.light, np.nan)
        piece.ink = np.where(part, whole.ink, '')
        torn_edge(piece)
        low = cropped(piece, (0, foot - 14 + sink, whole.width, foot))
        lay(out, low, left, 2 + sink)

    return strewn(out, 15, wedges, crumbs, inks)


def corbel_broken():
    """Its steps parted from one another: one on its foot, one tipped, one flat."""
    out = blank(44, 16)
    put(out, stone(17, 8, 92, base=0.52, wear=1), 'stone', 13, 8)
    put(out, stone(13, 7, 91, base=0.58, wear=0), 'stone', 4, 9)
    beam(out, (23, 3), (37, 12), 7, 'stone', 5, base=0.56)
    chipped(out, (4, 9, 3), (29, 8, 2), seed=2)

    return strewn(sunlit(out, 5), 15, ((1, 0), (3, 38)), ((0, 10), (4, 34)), ('stone',))


def squared_broken():
    return halves(squared(), 4, ((2, 38), (0, 0)), ((0, 20), (3, 36)), ('odd_stone', 'stone'))


def lotus_broken():
    return halves(lotus(), 3, ((3, 0), (1, 19)), ((4, 39), (1, 43), (2, 26)))


def step():
    """The block that stays: level on top, as wide as the step it makes."""
    out = blank(32, 32)
    lay(out, petals(32, 101), 0, 13)
    put(out, stone(32, 14, 102, base=0.6, wear=2), 'stone', 0, 0)
    put(out, stone(32, 9, 103, base=0.5, wear=1), 'stone', 0, 23)

    chipped(cracked(out, ((21, 24, 7),), 3), (31, 31, 4), (0, 13, 2), seed=4)
    stained(stained(out, 9, 3, 19, 4), 24, 12, 11, 7, 2)

    return shouldered(sunlit(out, 5, 0.4), 1, 13, 4, deep=3)
