"""One painted leg bent to where its foot is: the hip stays, the foot is stiff, what is between follows a
curve through the knee. Used by the bull and the ox.
"""
from collections import namedtuple

import numpy as np

from pk_boats_lib import curve, landed

# rows of hip, knee, ankle and sole, the leg's middle column at the first three, the column the foot stands
# on at rest, half the foot's length, and where the painting's own corner lies on the canvas
Limb = namedtuple('Limb', 'rows middles stands half origin')


def limb_bent(part, limb, foot, bob=0, aside=0):
    """`foot` is how far on it is, how high, how far its toe hangs in degrees, how far the knee comes on."""
    hip, knee, ankle, sole = limb.rows
    on, up, toe, forward = foot
    turn = np.radians(toe)
    height = sole - ankle
    # a tilted foot stands on its toe or its heel, not on its middle, so that is what meets the ground
    up += limb.half * abs(np.sin(turn))
    end = np.array([limb.stands + on + height * np.sin(turn), sole - up - height * np.cos(turn)])
    top = np.array([limb.middles[0], hip + bob])
    bend = top + (end - top) * (knee - hip) / (ankle - hip) + np.array([forward, 0])
    params = (hip, knee, ankle)
    left, head = limb.origin

    def place(x, y):
        x, y = x - left, y - head
        source = curve(list(zip(limb.middles, params)), params, np.clip(y, hip, ankle))
        target = curve([top, bend, end], params, np.clip(y, hip, ankle))
        down = np.clip((y - knee + 8) / (ankle - knee + 8), 0, 1)
        angle = turn * down**2 * (3 - 2 * down)
        off = x - source[:, 0]
        below = np.clip(y - ankle, 0, None)
        to_x = target[:, 0] + off * np.cos(angle) - below * np.sin(angle)
        to_y = target[:, 1] + off * np.sin(angle) + below * np.cos(angle)
        eased = np.clip((y - hip) / 14, 0, 1)
        still = y < hip

        return (np.where(still, x, x + (to_x - x) * eased) + aside + left, np.where(still, y + bob, to_y) + head)

    return landed(part, place)
