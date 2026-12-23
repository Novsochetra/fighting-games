"""The raiders' sledge (`dress/moat-hide-sledge`): a carved stone out of the temple on rollers, its moulding, its lit
corner and its row of petals plain to see, a mended tarp thrown over the rest and two ropes over it all."""
import numpy as np

from bm_props_covers import rollers
from bm_props_matter import blank, drawn, grounded, lay, outlined, painted, put
from bm_props_parts import knot, petals, roped
from bm_props_shapes import stone
from bm_props_wood import log

HOOK = ('.kkk.', 'khhok', 'khomk', 'khomk', 'khomm', '.kkmm')
HOOK_INKS = dict(k=('new_timber', 0), h=('new_timber', 0.92), o=('new_timber', 0.7), m=('new_timber', 0.5))
# the tarp: its first column, and how far down it hangs in each from there on, its hem torn
LEFT, HEM = 19, (4, 5, 7, 6, 9, 10, 9, 12, 13, 12, 14, 13, 15, 15, 14, 16, 14, 15, 15, 13, 14, 15, 14, 16, 15, 14, 13, 14)
# its folds: the column each starts at under the edge and how far it leans on the way down
FOLDS = ((25, -3), (43, 2))
PATCH = ('s.s.s.s', '.ooooo.', 'soooomd', '.ooomm.', 'soommmd', '.dmmdd.', 's.s.s.s')
PATCH_AT = (28, 5)
PATCH_LIGHT = dict(s=0.2, o=0.5, m=0.42, d=0.34)


def load(out):
    """The stone: two fillets and a hollow over a plain face, petals along its foot."""
    put(out, stone(38, 26, 3, base=0.56), 'stone', 8, 2)
    for row, light in ((3, 0.98), (4, 0.82), (5, 0.7), (6, 0.24), (7, 0.76)):
        out.light[row, 9:45] = light

    out.light[3:27, 9] = np.maximum(out.light[3:27, 9], 0.86)
    lay(out, petals(38, 6), 8, 16)


def tarp(out):
    for i, reach in enumerate(HEM):
        x = LEFT + i
        top = 1 if i < len(HEM) - 2 else 2 + i - len(HEM) + 2
        for y in range(top, reach + 1):
            light = 0.92 if y == top else 0.78 if y == top + 1 else 0.66 if x < 34 else 0.58
            out.light[y, x], out.ink[y, x] = 0.4 if y == reach else light, 'tarp'

        out.light[reach + 1, x], out.ink[reach + 1, x] = 0.04, 'tarp'
        # its shade on the stone
        if out.ink[reach + 2, x] == 'stone' and reach < 15:
            out.light[reach + 2, x] = min(out.light[reach + 2, x], 0.3)

    for start, lean in FOLDS:
        for y in range(2, 14):
            x = start + round(lean * y / 13)
            if y < HEM[x - LEFT] - 1:
                out.light[y, x], out.light[y, x - 1], out.light[y, x + 1] = 0.34, 0.5, 0.84

    left, top = PATCH_AT
    for down, row in enumerate(PATCH):
        for across, letter in enumerate(row):
            if letter != '.':
                out.light[top + down, left + across] = PATCH_LIGHT[letter]


def sledge():
    out = blank(50, 42)
    rollers(out, 41, (3, 14, 27, 38))
    load(out)
    put(out, log(48, 7, 9, base=0.6), 'new_timber', 2, 26)
    lay(out, drawn(HOOK, HOOK_INKS), 0, 21)
    tarp(out)
    for x in (14, 39):
        roped(out, x, 1, 28)
        knot(out, x - 1, 24)

    return grounded(painted(outlined(out, but=('rope',)), 'moat'), 'moat')
