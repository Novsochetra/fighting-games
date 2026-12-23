"""A temple window's turned stone bars: one alone, two on the ground, and the window they stood in."""
import numpy as np

from bm_props_matter import blank, lay, put, tight
from bm_props_parts import shaded
from bm_props_roof import cracked
from bm_props_shapes import crack, stone, turned
from bm_props_worn import chipped, shouldered, stained, sunlit

BALUSTER = [5, 5.6, 5.6, 4.4, 3.4, 3.4, 4.6, 5, 4.6, 3.2, 2.8, 3.2, 4.4, 4.8, 4.4, 3.2, 2.8, 3.2, 4.6, 5, 4.6, 3.4, 3.4, 4.4, 5.6, 5.6, 5]


def grooved(face, step=0.16):
    """The rings of a turned stone: every place its line narrows lies in shade, every swell is lit."""
    wide = (~np.isnan(face)).sum(1)
    for y in range(1, len(wide) - 1):
        mine = face[y] > 0.1
        if wide[y] <= wide[y - 1] and wide[y] <= wide[y + 1]:
            face[y, mine] -= step
        elif wide[y] >= wide[y - 1] and wide[y] > wide[y + 1]:
            face[y, mine] += step * 0.6

    return np.where(face > 0.1, np.clip(face, 0.16, 1), face)


def baluster(ink='stone', seed=4):
    face = grooved(turned(BALUSTER, seed, base=0.56))

    return put(blank(face.shape[1], face.shape[0]), face, ink)


def lying(halves, seed):
    """A bar on its side, lit along its upper edge as it was along its left one."""
    face = grooved(turned(halves, seed, base=0.56), 0.18).T

    return put(blank(face.shape[1], face.shape[0]), face, 'stone')


def balusters_fallen():
    """Two of a window's bars: one whole on its side, the foot of the other still standing next to it."""
    out = blank(40, 15)
    lay(out, lying(BALUSTER, 9), 0, 3)
    stump = tight(blank_cut(baluster(seed=4), 13))
    lay(out, stump, 28, 15 - stump.height)

    return shouldered(sunlit(out, 5, 0.5), 9, 7, 4, deep=1, hang=2, tufts=False)


def blank_cut(drawing, top):
    """The foot of a thing from the row `top` down, its break pale."""
    out = blank(drawing.width, drawing.height)
    out.light[top:], out.ink[top:] = drawing.light[top:], drawing.ink[top:]
    out.light[top] = np.where(out.light[top] >= 0, 0.0, np.nan)
    inside = out.light[top + 1] > 0.1
    out.light[top + 1][inside] = 0.9

    return out


# the wall seen through the window, and the stones its frame is built of: (x, y, wide, tall)
BEHIND = ((4, 4, 16, 11), (18, 3, 19, 12), (4, 14, 10, 11), (12, 14, 15, 11), (25, 14, 13, 11), (4, 23, 15, 11), (18, 23, 19, 11))
FRAME = ((0, 6, 7, 13), (0, 18, 7, 15), (35, 6, 7, 16), (35, 21, 7, 12), (0, 31, 24, 7), (23, 31, 19, 7), (0, 0, 27, 7), (26, 0, 16, 7))


def window():
    """A window of the gallery: its frame in eight stones, one bar whole, one cracked, one a stump, and the
    wall of the room in the shade behind them."""
    out = blank(42, 38)
    for i, (x, y, wide, tall) in enumerate(BEHIND):
        put(out, np.minimum(stone(wide, tall, i, base=0.24, corner=0, wear=0), 0.32), 'stone', x, y)

    shaded(out, (6, 6, 36, 10), 0.12)
    for i, x in enumerate((7, 25)):
        lay(out, baluster(seed=x), x, 5)

    crack(out.light, (30, 12), 7, 5)
    lay(out, blank_cut(baluster(seed=3), 15), 16, 5)
    for i, (x, y, wide, tall) in enumerate(FRAME):
        put(out, stone(wide, tall, 20 + i, base=0.6 - 0.03 * (i % 3), wear=1), 'odd_stone' if i == 3 else 'stone', x, y)

    chipped(cracked(out, ((33, 1, 5), (12, 32, 5)), 5), (41, 0, 6), (0, 37, 3), (26, 0, 2), seed=4)
    stained(stained(out, 3, 2, 22, 5), 37, 4, 14, 8, 2)

    return shouldered(sunlit(out, 6), 1, 14, 3, deep=3)
