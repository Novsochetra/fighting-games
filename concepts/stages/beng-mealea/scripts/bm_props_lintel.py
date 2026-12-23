"""The fallen lintel of the causeway: one garland in three equal loops, a round bud under each, a leaf
curling down where two of them meet. A pair of scrolls would look back at you."""
import numpy as np

from bm_props_hides import rubble
from bm_props_matter import blank, drawn, lay, put
from bm_props_parts import shaded
from bm_props_shapes import stone
from bm_props_worn import bitten, chipped, overgrown, shouldered, slid, stained, sunlit

WIDE, TALL, DROP = 52, 23, 4
# the relief two steps over its ground at most; only what looks up and left is a step lighter
GROUND_TONE = 0.42
TONES = dict(h=0.79, o=0.58, g=GROUND_TONE, s=0.15)
BUD = ('.hho.', 'hhooo', 'hooos', 'oooos', '.oss.')
CURL = ('.hhoo.', 'hhoooo', 'hoooos', 'hogoos', 'hogoos', '.hoos.', '.hoos.', '..hoos', '...oos', '....s.')
LOOP, FIRST = 15, 3


def cut(rows):
    return drawn(rows, {letter: ('stone', light) for letter, light in TONES.items()})


def garland(out, left, top):
    """One loop: three rows thick, bound at every fourth column, its own line of shade under it."""
    for step in range(LOOP + 1):
        y = top + round(4 * np.sin(step / LOOP * np.pi))
        out.light[y:y + 4, left + step] = TONES['h'], TONES['o'], TONES['o'], TONES['s']
        if step % 4 == 2:
            out.light[y + 1:y + 3, left + step] = GROUND_TONE

    return out


def garland_slab():
    """The lintel lying level: two mouldings, and the garland between them in low relief."""
    out = put(blank(WIDE, TALL), stone(WIDE, TALL, 53, base=0.5, wear=0, rough=0.08), 'stone')
    out.light[1:4, 1:-1] = np.array([0.98, 0.8, 0.6])[:, None]
    out.light[-4:-1, 1:-1] = np.array([0.8, 0.6, 0.42])[:, None]
    out.light[5:-5, 1:-1] = GROUND_TONE
    out.light[4, 1:-1] = out.light[-5, 1:-1] = 0.15
    joints = [FIRST + LOOP * i for i in range(4)]
    for left in joints[:-1]:
        garland(out, left, 5)
        lay(out, cut(BUD), left + LOOP // 2 - 2, 13)

    for x in joints:
        lay(out, cut(CURL), x - 2, 5)

    return out


def lintel():
    """One end of it still up on a block, the other down among what broke under it."""
    out = blank(52, 36)
    rubble(out, [(12, 21, 24, 15), (32, 25, 14, 11)], 48)
    shaded(out, (10, 20, 48, 33), 0.3)
    slab = slid(garland_slab(), DROP)
    y, x = np.mgrid[0:slab.height, 0:slab.width]
    bitten(slab, x > 54 - y * 0.42)
    chipped(slab, (0, 0, 4), (20, TALL + 2, 3), seed=3)
    stained(slab, 12, 3, 16, 5, 2)
    lay(out, overgrown(slab, (7, 2), (7, 3.4), 5), 0, 0)
    rubble(out, [(1, 23, 13, 13), (13, 28, 14, 8), (27, 29, 10, 7), (38, 27, 13, 9)], 51, odd=(1,))
    grassed(out, ((14, 29), (25, 30), (37, 30)))

    return shouldered(sunlit(out, 8, 0.5), 2, 10, 4, deep=2)


def grassed(out, spots, ink='leaf'):
    """A few blades from each joint, never two alike."""
    for i, (x, foot) in enumerate(spots):
        for step, (aside, long) in enumerate(((-2, 4), (0, 6), (2, 5), (3, 3))):
            for up in range(long - i % 2):
                column = x + round(aside * (0.4 + up / long))
                if 0 <= column < out.width and foot - up >= 0:
                    out.light[foot - up, column], out.ink[foot - up, column] = min(0.92, 0.36 + up * 0.13 + 0.06 * step), ink

    return out
