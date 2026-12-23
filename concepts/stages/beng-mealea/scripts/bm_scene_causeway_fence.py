"""The thorn fence before the ferry's stage (`sprites/lake/bm-fence-moat`): the raiders' own, of old grey poles with
cut thorn branches lashed into it, brown and forked, only their butts pale, so nothing yellow stands between the bamboo
behind it and the gong it shuts off. Its long ones look at whoever comes along the road; toward the gong it has only
short ones, so the two stay two things."""
import numpy as np
from PIL import Image

from bm_props_matter import blank, drawn, lay
from bm_sets_canes import band, cane, knot
from bm_sets_cut import LINE, in_zone
from bm_sets_parts import flipped
from bm_sets_thorns import FENCE, FOOT, lashed, stakes

BARK = dict(k=('stone', LINE), d=('laterite', 0.18), b=('root', 0.54), B=('root', 0.8), g=('moss', 0.5), c=('straw', 0.86))
# each points to the left, its cut butt at the right
BRANCHES = dict(
    long=('kk...k......', 'kdkk.kk.....', '.kkdkkdk....', '...kbbbkkk..', '.kkkkkgBBbkk', 'kdbbkkkkbBBc', '.kkk...kkkbc', '..........kk'),
    up=('k........', 'kk..kk...', 'kdk.kdk..', '.kbkkbk..', '.kkBkbk..', 'kdkkBgk..', 'kkk.kBbkk', '....kkBBc', '......kbc', '.......kk'),
    down=('......kkk', '...kkkbBc', '.kkbBBgbc', 'kdbkkkbkk', 'kkk.kdk..', '.....kk..', '.....k...'),
    short=('kk..k.', 'kdkkdk', '.kbBBc', '..kkbc', '....kk'),
)

# what each part is made of here, and how much lighter or darker than in the shared one
OLD = dict(bamboo=('old_timber', 0.02), earth=('old_timber', -0.12), straw=('old_timber', 0.16), rope=('rope', -0.06))
# (kind, side, x, y) of those that stay on it to the last, and of those the first blows take
WEST = (('up', 'left', 2, 2), ('short', 'left', 4, 10), ('long', 'left', 0, 17), ('up', 'left', 2, 23), ('down', 'left', 2, 35), ('up', 'left', 14, 23))
EAST = (('short', 'right', 32, 20), ('short', 'right', 32, 32))
INNER = (('up', 'right', 20, 19), ('up', 'right', 21, 32))


def aged(drawing):
    ink = drawing.ink.copy()
    lit = drawing.light > 0.1
    for was, (now, by) in OLD.items():
        mine = ink == was
        drawing.ink[mine] = now
        drawing.light[mine & lit] = np.clip(drawing.light[mine & lit] + by, 0.12, 1)

    return drawing


def thorned(out, places):
    """(kind, side, x, y): a branch by the corner of its picture."""
    for kind, side, x, y in places:
        one = drawn(BRANCHES[kind], BARK)
        lay(out, one if side == 'left' else flipped(one), x, y)

    return out


def whole():
    out = blank(*FENCE)
    cane(out, 13, 6, FOOT, 5, dim=0.24, joints=(10, 25))
    cane(out, 20, 4, FOOT, 4, dim=0.34, joints=(13, 26))
    cane(out, 25, 3, FOOT, 4, dim=0.2, joints=(17, 30))
    cane(out, 16, 1, FOOT, 5, 'straw', dim=0.04, joints=(8, 21, 34))
    cane(out, 22, 7, FOOT, 5, dim=0.06, joints=(6, 20, 30))
    lashed(lashed(stakes(out, (4, 5)), 14), 31)

    return thorned(aged(out), WEST + EAST + INNER)


def half():
    out = blank(*FENCE)
    cane(out, 13, 8, FOOT, 5, dim=0.24, joints=(10, 25))
    cane(out, 20, 19, FOOT, 4, dim=0.34, lean=2, joints=(13,), snapped=True)
    cane(out, 25, 25, FOOT, 4, dim=0.2, lean=3, joints=(9,), snapped=True)
    cane(out, 16, 13, FOOT, 5, 'straw', dim=0.04, joints=(8, 21), snapped=True)
    cane(out, 22, 22, FOOT, 5, dim=0.06, lean=4, joints=(12,), snapped=True)
    stakes(out, (4, 20))
    band(out, 14, 14, 17)
    knot(out, 8, 13)
    lashed(out, 31)

    return thorned(aged(out), WEST + EAST[1:] + INNER[1:])


def stumps():
    out = blank(*FENCE)
    cane(out, 13, 34, FOOT, 5, dim=0.24, joints=(), snapped=True)
    cane(out, 25, 35, FOOT, 4, dim=0.2, joints=(), snapped=True)
    cane(out, 16, 31, FOOT, 5, 'straw', dim=0.04, joints=(6,), snapped=True)
    cane(out, 21, 33, FOOT, 5, dim=0.06, lean=2, joints=(4,), snapped=True)
    lashed(stakes(out, (25, 29)), 36)

    return thorned(aged(out), [('up', 'left', 2, 25), ('down', 'left', 2, 36), ('short', 'right', 32, 33)])


def fence():
    return Image.fromarray(np.hstack([np.asarray(in_zone(make(), 'moat')) for make in (whole, half, stumps)]))
