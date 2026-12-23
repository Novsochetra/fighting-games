"""The raiders' thorn fence, whole, half broken and down to its stumps on the same feet. After
thorns.png (bm_sets_canes.py)."""
from bm_props_matter import blank
from bm_sets_canes import band, cane, knot, thorned

FENCE, FOOT = (42, 43), 42
STAKE = dict(wide=5, ink='earth')


def stakes(out, tops):
    for x, top, joints in zip((9, 28), tops, ((12, 25), (9, 23))):
        cane(out, x, top, FOOT, dim=0.06, joints=joints, **STAKE)

    return out


def lashed(out, y, left=14, right=27, sag=0):
    band(out, y, left, right, sag)
    knot(out, 8, y - 1)
    if right > 26:
        knot(out, 27, y - 1)

    return out


def whole():
    out = blank(*FENCE)
    cane(out, 13, 6, FOOT, 5, dim=0.24, joints=(10, 25))
    cane(out, 20, 4, FOOT, 4, dim=0.34, joints=(13, 26))
    cane(out, 25, 3, FOOT, 4, dim=0.2, joints=(17, 30))
    cane(out, 16, 1, FOOT, 5, 'straw', dim=0.04, joints=(8, 21, 34))
    cane(out, 22, 7, FOOT, 5, dim=0.06, joints=(6, 20, 30))
    lashed(lashed(stakes(out, (4, 5)), 14), 31)

    return thorned(out, [
        ('up', 'left', 2, 2), ('short', 'left', 4, 10), ('long', 'left', 0, 17), ('up', 'left', 2, 23),
        ('down', 'left', 2, 35), ('up', 'right', 32, 3), ('long', 'right', 31, 14), ('short', 'right', 32, 23),
        ('up', 'right', 32, 26), ('down', 'right', 32, 35), ('up', 'right', 20, 19), ('up', 'left', 14, 23),
        ('long', 'right', 15, 35),
    ])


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

    return thorned(out, [
        ('up', 'left', 2, 2), ('short', 'left', 4, 10), ('long', 'left', 0, 17), ('up', 'left', 2, 23),
        ('down', 'left', 2, 35), ('high', 'right', 29, 13), ('up', 'right', 32, 23), ('down', 'right', 32, 35),
        ('up', 'left', 14, 23), ('long', 'right', 15, 35),
    ])


def stumps():
    out = blank(*FENCE)
    cane(out, 13, 34, FOOT, 5, dim=0.24, joints=(), snapped=True)
    cane(out, 25, 35, FOOT, 4, dim=0.2, joints=(), snapped=True)
    cane(out, 16, 31, FOOT, 5, 'straw', dim=0.04, joints=(6,), snapped=True)
    cane(out, 21, 33, FOOT, 5, dim=0.06, lean=2, joints=(4,), snapped=True)
    lashed(stakes(out, (25, 29)), 36)

    return thorned(out, [
        ('up', 'left', 2, 25), ('down', 'left', 2, 36), ('long', 'right', 31, 31), ('high', 'right', 20, 26),
    ])


FENCES = (whole, half, stumps)
