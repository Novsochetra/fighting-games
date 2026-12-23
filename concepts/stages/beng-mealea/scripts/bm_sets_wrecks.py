"""The raiders' dugouts turned over and broken, out of the same hulls (bm_sets_dugout.py)."""
import numpy as np

from bm_props_matter import Drawing, lay
from bm_sets_cut import columns, cut, lined, matter
from bm_sets_dugout import NEW, OLD, WIDE, hull
from bm_sets_parts import over


def keel_up(spec):
    """The hull turned over, lit on its back now that its back is up."""
    whole = hull(spec)
    turned = Drawing(whole.light[::-1].copy(), whole.ink[::-1].copy())
    face = turned.light > 0
    depth = np.cumsum(face, axis=0)
    glow = np.select([depth == 1, depth == 2, depth < 6], [0.34, 0.2, 0.08], -0.06)
    turned.light[face] = np.clip(turned.light + glow, 0.12, 0.95)[face]

    return turned


def broken(part, side):
    """One half of the hull, its torn end jagged, raw wood showing along it."""
    torn = (0, 0, 2, 2, 3, 5, 4, 1, 1, 2, 4, 6, 5, 3, 1, 0, 2, 3)
    for y in range(part.height):
        gone = torn[y % len(torn)]
        lost = slice(0, gone) if side == 'left' else slice(part.width - gone, part.width)
        part.light[y, lost], part.ink[y, lost] = np.nan, ''
        raw = slice(gone, gone + 3) if side == 'left' else slice(part.width - gone - 3, part.width - gone)
        solid = part.light[y, raw] > 0
        part.light[y, raw][solid], part.ink[y, raw][solid] = 0.86, 'straw'

    return lined(part)


def wreck(spec=None):
    whole = keel_up(spec or NEW)
    stern = broken(columns(whole, ((0, 50),)), 'right')
    prow = broken(columns(whole, ((46, WIDE),)), 'left')
    out = over((WIDE + 4, 30), (prow, 50, 4), (stern, 0, 1))

    return lay(out, matter(cut('raft', (69, 163, 115, 170)), 'bamboo'), 38, 18)


def old_wreck():
    return wreck(OLD)
