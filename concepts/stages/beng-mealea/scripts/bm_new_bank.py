"""The bank the road begins on, off the finished screen `bank-a`, which begins where the zone's road does. The
painted bank lies too high: all of it goes down to the walk line, and the great trunk is longer by as much."""
import numpy as np

from bm_new_front import front
from bm_new_join import taller

AT, END = -300, 300
# the stair begins this much further on
ON = 4
LOWER, TRUNK_AT = 17, 52
SMOKE = (slice(133, 153), slice(193, 210))


def lay(road):
    painted = front('bank')[:, :END]
    # the smoke of the incense is no stone
    wisp = painted[SMOKE]
    red, blue = wisp[..., 0], wisp[..., 2]
    wisp[np.abs(red - blue) < 42] = 0

    bank = np.concatenate([painted, painted[:, -ON:]], axis=1)
    road.lay(taller(bank, TRUNK_AT, LOWER)[:216], AT, 0)
