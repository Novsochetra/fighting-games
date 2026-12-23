"""The Sawyer's boards: a stack no two of whose boards are of one length or one cut, one of them slid off and
leaning on the rest, the saw hung where he left it."""
import numpy as np

from bm_props_bits import beam, heap
from bm_props_matter import blank, drawn, lay, put
from bm_props_parts import knot, roped, shaded
from bm_props_shapes import crack, stone
from bm_props_wood import board

SAW = (
    '....kkkk.', '...kwwwwk', '...kwkkwk', '...kwk.kk', '...kwwk..', '....kok..', '...khmmk.', '...khmmk.', '...khmmdk', '...khmmk.',
    '...khmmdk', '..khmmmk.', '..khmmmdk', '..khmmmk.', '..khmmmdk', '..khmmmk.', '.khhmmmdk', '.khmmmmk.', '.khmmmmdk', '.khmmmmk.',
    '.kkkkkkk.')
SAW_INKS = dict(k=('iron', 0), w=('new_timber', 0.6), o=('rope', 0.8), h=('iron', 1.0), m=('iron', 0.74), d=('iron', 0.4))
# from the ground up: (from, to, how thick, how light); two short ones make a layer where a long one ran out
LAYERS = (
    ((0, 50, 7, 0.5),), ((2, 47, 6, 0.6),), ((1, 24, 6, 0.54), (25, 49, 6, 0.64)), ((0, 45, 7, 0.56),), ((3, 48, 6, 0.66),),
    ((2, 30, 6, 0.6), (31, 46, 6, 0.5)), ((4, 43, 7, 0.64),),
)
# the sawn end of a board turned to us: pale, a dark ring or a split in it
END = (0.86, 0.96, 0.7)


def sawn_board(out, left, right, y, thick, light, seed):
    """Its long grain, a knot now and then, and its pale end."""
    put(out, board(right - left, thick, seed, base=light, streak=0.2), 'new_timber', left, y)
    out.light[y + 1:y + thick - 1, right - 4:right - 1] = END
    out.light[y + thick // 2, right - 3] = 0.42
    out.light[y + 1:y + thick - 1, right - 5] = 0.2
    if seed % 3 == 0 and right - left > 26:
        spot = left + 8 + seed % 11
        out.light[y + 2:y + 4, spot:spot + 2] = 0.16
        out.light[y + 4, spot:spot + 2] = 0.86

    return out


def plank_stack():
    out = blank(52, 43)
    put(out, np.full((38, 38), 0.12), 'new_timber', 5, 3)
    foot = 43
    for i, layer in enumerate(LAYERS):
        thick = layer[0][2]
        foot -= thick - 1
        for left, right, _, light in layer:
            sawn_board(out, left, right, foot - 1, thick, light, 51 + i * 5 + left % 3)

        if i in (1, 4):
            for x in (6, 22, 40):
                put(out, stone(6, 3, x, base=0.4, corner=0, wear=0), 'new_timber', x, foot - 3)

            foot -= 1

    crack(out.light, (12, 22), 4, 3)
    roped(out, 9, foot - 1, 42)
    knot(out, 8, foot + 5)
    lay(shaded(out, (25, foot + 4, 29, foot + 22), 0.3), drawn(SAW, SAW_INKS), 17, foot)
    shaded(out, (39, foot + 6, 43, 42), 0.2)
    beam(out, (48, 41.5), (37.5, 2.5), 5.4, 'new_timber', 9, base=0.62, streak=0.2)

    return lay(out, heap(19, 6, 4, 'straw', base=0.8), 14, 37)
