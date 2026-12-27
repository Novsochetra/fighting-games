"""How the bull walks: twenty frames of one full stride. A foot on the ground goes back 4 picture px a
frame, which is what the ground does under him, so it never slides.
"""
import numpy as np

from pk_boats_bull_parts import SHIFT, SOLES
from pk_boats_lib import blank, closed, landed, lined, over
from pk_boats_limb import Limb, limb_bent

FRAMES = 20
STEP = 4
STANCE = 14
REACH = 28
# a foot in the air, frame by frame: how far on, how high, how far its toe hangs, how far the knee comes on
SWING = {
    'fore': [(-27, 1, 20, 3), (-20, 4, 42, 6), (-6, 6, 50, 9), (12, 6, 32, 9), (25, 4, 8, 5), (31, 1, -7, 1)],
    'hind': [(-27, 1, 18, 5), (-20, 5, 28, 9), (-5, 8, 24, 12), (12, 8, 12, 9), (25, 5, 2, 5), (31, 1, -6, 0)],
}
# rows of the hip, the knee, the ankle and the sole, the middle of the leg at the first three, as painted,
# where the foot stands at rest, and half its length
SPINES = {
    'hind': ((74, 104, 134, SOLES), (58, 67, 72), 57, 12),
    'fore': ((70, 114, 134, SOLES), (142, 131, 123), 147, 12),
}
# when each foot comes down, in frames
FALLS = {('hind', 'near'): 0, ('fore', 'near'): 5, ('hind', 'far'): 10, ('fore', 'far'): 15}
FAR = {'hind': 5, 'fore': 7}
SWAY = (0, 0, 1, 1, 1, 1, 1, 0, 0, 0) * 2


def footfall(kind, since):
    """Where the foot is `since` frames after it came down: on, up, toe, knee."""
    since %= FRAMES
    if since < STANCE:
        heel = 7 if since == STANCE - 1 else 0
        return REACH - STEP * since, 0, heel, 2

    return SWING[kind][since - STANCE]


def bent(part, kind, foot, bob=0, aside=0):
    return limb_bent(part, Limb(*SPINES[kind], SHIFT), foot, bob, aside)


def tail_swung(tail, swing):
    top = 62

    def place(x, y):
        down = np.clip((y - SHIFT[1] - top) / 50, 0, 1.1)
        return x + swing * down**1.4, y - abs(swing) * 0.12 * down

    return landed(tail, place)


def bell_swung(bell, swing, top=SHIFT[1] + 88):
    def place(x, y):
        down = np.clip((y - top) / 18, 0, 1.2)
        return x + swing * down, y

    return landed(bell, place)


def standing(parts, feet, bob, swings):
    """One frame of the body: `feet` gives each foot, `swings` the tail's and the bell's."""
    out = blank(parts['body'].shape[1], parts['body'].shape[0])
    for kind in ('fore', 'hind'):
        far = bent(parts['far-' + kind], kind, feet[kind, 'far'], bob, FAR[kind])
        over(out, lined(far))
    over(out, parts['body'], 0, bob)
    over(out, tail_swung(parts['tail'], swings[0]), 0, bob)
    for kind in ('hind', 'fore'):
        over(out, bent(parts[kind], kind, feet[kind, 'near'], bob))
    over(out, parts['cloth'], 0, bob)
    over(out, parts['cord'], 0, bob)
    over(out, bell_swung(parts['bell'], swings[1]), 0, bob)

    return closed(out)


def walking(parts, frame):
    feet = {(kind, side): footfall(kind, frame - fall) for (kind, side), fall in FALLS.items()}
    turn = 2 * np.pi * frame / FRAMES
    swings = (6 * np.sin(turn), 2.2 * np.sin(2 * turn + 0.6))

    return standing(parts, feet, SWAY[frame], swings)
