"""The raiders' block hoist, out of hoist.png at its own pixels: its frame drawn in to a deck of 100 and
made higher, the block let down on its rope, no feet under it, for it hangs; dark, or its lamp burning."""
import numpy as np

from bm_props_matter import blank, drawn, lay
from bm_sets_cut import LINE, columns, cut, lined, matter, rows
from bm_sets_parts import ROPE, STRAND, flame, lamp, lashing, over

WIDE, WALK = 100, 90
TALL = WALK + 15
LAMP = (78, WALK - 12)
NAMES = 'new_timber rope iron bamboo'
RING = ('.kkk.', 'kiIdk', 'kk.kk')
RING_INKS = dict(k=('iron', LINE), I=('iron', 0.95), i=('iron', 0.7), d=('iron', 0.45))


def frame():
    """Two posts and the beam across them."""
    top = columns(matter(cut('hoist', (0, 10, 146, 33)), 'new_timber iron'), ((21, 71), (96, 146)))
    out = lay(blank(WIDE, TALL), top)
    for x, first in ((3, 24), (89, 135)):
        post = matter(cut('hoist', (first, 33, first + 9, 89)), 'new_timber')
        lay(out, post, x, 23)
        lay(out, rows(post, ((8, 24),)), x, WALK - 14)

    return out


def slings():
    """The rail and the two ropes the deck hangs on, drawn in round the middle of the frame. Their gong is left out: it
    would stand in the way of whoever fights there."""
    band = matter(cut('hoist', (0, 44, 146, 78)), NAMES)

    return columns(band, (*((100, 104),) * 5, (100, 103), (68, 104), (100, 104), (100, 104), (109, 111), (126, 133)))


def block():
    out = blank(20, 50)
    lay(out, matter(cut('hoist', (73, 26, 93, 44)), NAMES), 0, 32)
    lay(out, lashing(24), 8, 9)

    return lay(out, matter(cut('hoist', (79, 15, 88, 24)), 'iron'), 6, 0)


def deck():
    planks = columns(matter(cut('hoist', (0, 82, 146, 89)), 'new_timber'), ((33, 83), (85, 135)))
    planks.light[[0, 6]] = LINE
    beam = matter(cut('hoist', (37, 17, 75, 25)), 'new_timber')
    out = blank(WIDE, 15)
    for x in (6, 44):
        lay(out, columns(beam, ((0, 38),) if x == 6 else ((0, 38), (0, 12))), x, 6)

    return lay(out, planks, 0, 0)


def hoist():
    out = over(
        (WIDE, TALL), (slings(), 12, WALK - 35), (frame(), 0, 0), (block(), 40, 5), (deck(), 0, WALK - 1),
    )
    for x in (35, 61):
        lay(out, drawn(RING, RING_INKS), x, WALK - 4)

    return lined(lay(out, lamp(), LAMP[0] - 5, WALK - 8), but=('rope',))


def warmed(out, spot, reach=30):
    """What stands near a flame, a step or two lighter towards it."""
    y, x = np.mgrid[0:out.height, 0:out.width]
    far = np.hypot(x - spot[0], (y - spot[1]) * 1.15)
    lit = out.light > 0
    gain = np.select([far < reach * 0.4, far < reach * 0.7, far < reach], [0.24, 0.14, 0.07], 0)
    out.light[lit] = np.minimum(1, out.light + gain)[lit]

    return out


def hoist_lit(turn=0):
    out = warmed(hoist(), LAMP, 30 + turn % 2 * 3)

    return lay(out, flame(turn), LAMP[0] - 2, LAMP[1] - 1)
