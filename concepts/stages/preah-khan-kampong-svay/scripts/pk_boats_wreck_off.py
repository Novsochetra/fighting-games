"""The other way the raiders' cart goes over, so that two wrecks on the bed are not brothers: its wheel comes off, runs on
ahead and stops against the floor that fell there; the box drops on its belly, its jars fly out and break, and the lower
floor lies across what is left. Used by `pk_boats_wreck.py`.
"""
import numpy as np

from pk_boats_cart import ORIGIN, stage
from pk_boats_lib import LINE, over, ringed, swept
from pk_boats_wheel import HUB, INNER, MIDDLE, OUTER, emptied, polar, turned_wheel

# the box and its frame beside the wheel, which are drawn on behind it: rows, and the plain columns they come from
BOARDS, FRAME = ((84, 101), (117, 131), 88), ((101, 111), (118, 133), 64)
BELLY = 111
# the inside of its far boards
FAR_SIDE = (50, 50, 52)
AXLE = [(20, 18, 26), (104, 80, 56), (146, 108, 66), (186, 138, 80)]
# frame by frame: how far on the box is, how much of the wheel's height it has lost, and how far its nose is down
BOX = ((2, 0, 4), (6, 0, 8), (10, 0.1, 11), (14, 0.6, 13), (17, 1, 9), (18, 0.9, 3), (18, 1, 5))
# where the wheel is, how high over the ground, and how far round
WHEEL = {1: (87.5, 0, 0), 2: (98, 0, 22), 3: (134, 7, 90), 4: (176, 1, 168), 5: (214, 0, 240), 6: (211, 0, 234)}
# as deep as the box sinks once nothing holds it up
SUNK = 19
# the two pots on their way out of it, the clay one over the tail, the pale one over the nose, and what is left of one
POTS_FLY = ({3: ((66, 66), -40), 4: ((48, 46), -80), 5: ((37, 16), -96), 6: ((35, 11), -90)}, {3: ((118, 72), 30), 4: ((128, 40), 75)})
LANDED, BROKEN_AT = 5, ((128, 0),)


def wheel_alone(cells, round_by):
    """The wheel cut out of the cart, so far round, air between its spokes and its own line round it."""
    cart = emptied(stage(cells), ORIGIN)
    radius, _ = polar(cart.shape, ORIGIN)
    cart[(radius > HUB) & (radius < INNER)] = 0
    cart[radius >= OUTER - 1] = LINE
    cart[radius >= OUTER] = 0

    return turned_wheel(cart, 8 + round_by, ORIGIN)


def unladen(out, bays):
    """The load is out of it: air over the box, and its far side a dark board behind the near one."""
    x, y = ORIGIN
    for left, right in bays:
        out[y + 60:y + 80, x + left:x + right] = 0
        out[y + 80:y + 83, x + left:x + right] = (*FAR_SIDE, 255)

    return out


def plain(patch):
    """The columns of a patch with no joint of the boards in them."""
    dark = (patch[..., :3].max(2) < 40).sum(0)

    return patch[:, dark <= dark.min()]


def box_alone(tail, bays=()):
    """The box without its wheel: its boards and its frame drawn on where that was, and the end of the axle."""
    out = unladen(tail.copy(), bays)
    x, y = ORIGIN
    radius, _ = polar(out.shape, ORIGIN)
    gone = radius < OUTER + 1.6
    for (top, foot), (left, right), joint in (BOARDS, FRAME):
        patch = plain(tail[y + top:y + foot, x + left:x + right])
        patch = np.concatenate([patch, patch[:, ::-1]], 1)
        for column in np.flatnonzero(gone[y + top:y + foot].any(0)):
            here = gone[y + top:y + foot, column]
            strip = patch[:, column % patch.shape[1]].copy()
            strip[:, :3] = LINE[:3] if column == x + joint else strip[:, :3]
            out[y + top:y + foot, column][here] = strip[here]
    under = np.zeros_like(gone)
    under[y + BELLY:] = True
    out[under & gone] = 0
    out[y + BELLY + 6:] = 0
    axle, _ = polar(out.shape, (ORIGIN[0], ORIGIN[1] - 7))
    for tone, reach in enumerate((6.5, 5.5, 4, 2.2)):
        out[axle < reach] = (*AXLE[tone], 255)

    return ringed(swept(out, 30))


def parts(cells, tail):
    """What the way goes over in, each piece cut once."""
    load = cells.load

    return {'box': (box_alone(tail), box_alone(tail, load.bays)), 'wheel': {step: wheel_alone(cells, way[2]) for step, way in WHEEL.items()},
            'pots': [load.loose(0), load.loose(1)], 'broken': load.broken()}


def hull(out, pieces, step, turned, ground):
    """The box and the wheel ahead of it, at a step; `turned` is the turning of `pk_boats_wreck.py`."""
    on, lost, nose = BOX[step]
    middle = (MIDDLE[0] + ORIGIN[0], MIDDLE[1] + ORIGIN[1])
    x, high, _ = WHEEL[step]
    over(out, turned(pieces['box'][step > 2], nose, middle, (middle[0] + on, ground - OUTER + SUNK * lost)))

    return over(out, turned(pieces['wheel'][step], 0, middle, (x, ground - OUTER - high)))


def load(out, pieces, step, turned, ground):
    """The pots on their way out of the box and where they lie."""
    for pot, way in zip(pieces['pots'], POTS_FLY):
        if step in way:
            spot, turn = way[step]
            over(out, turned(pot, turn, (13, 10), (spot[0], ground - spot[1])))
    if step >= LANDED:
        for x, turn in BROKEN_AT:
            over(out, turned(pieces['broken'], turn, (20, 18), (x, ground - 2)))

    return out
