"""The raiders' tools: what splits a stone, saws a beam and lifts a block out of the temple."""
import numpy as np

from bm_props_bits import beam, heap
from bm_props_planks import SAW, SAW_INKS
from bm_props_lines import grow
from bm_props_matter import blank, drawn, lay, put
from bm_props_parts import shaded
from bm_props_shapes import stone, turned
from bm_props_wood import board, log
from bm_props_worn import chipped, shouldered, sunlit

IRON = dict(k=('iron', 0.05), h=('iron', 1.0), m=('iron', 0.72), d=('iron', 0.44), w=('new_timber', 0.86), o=('new_timber', 0.62),
            b=('new_timber', 0.36), n=('new_timber', 0.05))
MALLET = ('.nnnnnnn.', 'nwwwwwwon', 'nwoooooon', 'nooooobbn', '.nnwobnn.', '...wob...', '...wob...', '...wob...', '...wob...', '...wob...',
          '...wob...', '...wob...', '...wob...', '...nnn...')
WEDGE = ('nnnnnn', 'nwwoon', '.nwon.', '.nwon.', '.nwon.', '..non.', '..nn..')
CHISELS = ('.k..k...', 'khkkhk.k', 'khkkhkkh', 'khkkhkkh', 'nwnnwnkh', 'nwnnwnnw', 'nonnonnw', 'nonnonno')


# half the bag's width from its mouth down: it slumps, and its foot spreads
BAG = [10.4, 10.8, 11, 11.2, 11.6, 12, 12.4, 12.8, 13, 13, 13, 13, 12.6, 11.6]


def tool_bag():
    """A canvas bag open at the top, chisels and a mallet standing out of it, its rope handle hanging."""
    out = blank(28, 28)
    lay(out, drawn(MALLET, IRON), 14, 0)
    lay(out, drawn(CHISELS, IRON), 5, 7)
    face = turned(BAG, 6, base=0.56, rough=0.16, tilt=0.3)
    put(out, face, 'tarp', 1, 14)
    out.light[15, 4:24], out.light[16, 4:24], out.light[17, 4:24] = 0.92, 0.72, 0.2
    for x, long in ((9, 5), (18, 6), (22, 4)):
        out.light[19:19 + long, x], out.light[19:19 + long, x + 1] = 0.26, 0.74

    grow(out, ((8, 16), (9, 22), (14, 24), (19, 22), (20, 16)), (2.4, 2.4), 3, 'rope', base=0.66, swell=0)
    for x in (8, 20):
        out.light[16, x], out.ink[16, x] = 0.9, 'bronze'

    return out


def saw_horse():
    """A trestle, a baulk on it half sawn through, the saw still in the cut, dust under it."""
    out = blank(48, 34)
    for x in (9, 36):
        beam(out, (x, 16), (x - 7, 33), 4.4, 'new_timber', x, base=0.5)
        beam(out, (x, 16), (x + 7, 33), 4.4, 'new_timber', x + 1, base=0.42)
        put(out, board(10, 4, x, base=0.44), 'new_timber', x - 5, 25)

    put(out, log(48, 10, 8, base=0.62), 'new_timber', 0, 10)
    lay(shaded(out, (27, 11, 30, 19), 0.3), drawn(SAW[:16], SAW_INKS), 19, 0)

    return lay(out, heap(20, 6, 4, 'straw', base=0.8), 15, 28)


def split_block():
    """A block half split: three wedges driven along its seam, the mallet left leaning."""
    out = blank(36, 28)
    block = put(blank(30, 20), stone(30, 20, 15, base=0.56), 'odd_stone')
    lay(out, sunlit(chipped(block, (0, 19, 3), (29, 0, 3), seed=5), 4), 0, 8)
    for i, x in enumerate((4, 12, 20)):
        lay(out, drawn(WEDGE, IRON), x, 3 + (i == 1))
        out.light[9:13 + i * 2, x + 3], out.light[9:13 + i * 2, x + 4] = 0.05, 0.9

    out.light[13:26, 13], out.light[13:26, 14] = 0.05, 0.86

    return lay(out, drawn(MALLET, IRON), 27, 14)


CLAW = ('..kkkk..', '.khhhmk.', 'khhkkmmk', 'khk..kmk', '.k...kmk')
# across a round bar: its dark edge, the light along it, its body, its dark edge
ROD = (0.05, 0.82, 0.5, 0.05)


def bar(out, foot, top):
    """A crowbar, row by row so its light runs unbroken, its claw bent over at the top, a worn chisel foot."""
    for y in range(top[1], foot[1] + 1):
        x = round(np.interp(y, (top[1], foot[1]), (top[0], foot[0])))
        thin = y > foot[1] - 2
        out.light[y, x - 1:x + (2 if thin else 3)] = ROD[:3] if thin else ROD
        out.ink[y, x - 1:x + (2 if thin else 3)] = 'iron'

    return lay(out, drawn(CLAW, IRON), top[0] - 6, top[1] - 3)


def crowbars():
    """Two bars and a cane lever, all leaning one way on the block they are for."""
    out = blank(30, 40)
    beam(out, (3, 38), (19, 5), 4.4, 'bamboo', 5, base=0.56)
    face = put(blank(20, 16), stone(20, 16, 13, base=0.54), 'odd_stone')
    lay(out, shouldered(sunlit(chipped(face, (19, 0, 4), seed=3), 4), 9, 8, 5, deep=2, tufts=False), 10, 24)
    bar(out, (9, 39), (17, 9))
    bar(out, (18, 39), (25, 14))

    return out
