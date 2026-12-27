"""The rest of the bank he rides along, on both sides of the length by the last water (`pk_baray_painted_bank.py`), out of the same
plates and those of the sheet `baray-parts`: from under the old landing to that length (`baray/painted-lip-west`, `-weir`), and from
it (`-cart`) to the tongue that falls to the water before the wall (`-road`, `-stair`), where old stones look out of the clay. The
old landing is drawn over the bank: `baray/landing-mud` is that part of it again, before the feet of its piers.

    ~/flux3-env/bin/python pk_baray_painted_bank_ends.py
"""
from functools import cache

import numpy as np

from pk_baray_painted_bank import BEFORE, FILLED, FIRST, OVER, PAST, PAST_IT, ROOM, UNDER_IT, ramp, with_water
from pk_baray_painted_laid import TOP, laid
from pk_baray_painted_plates import moved
from pk_baray_painted_tones import kept
from pk_baray_painted_water import POOL_ROW, near
from pk_wall_painted_cut import solid

# as `BEFORE`: name, offset, row, turned over
WEST = (('shield', -34, 164, False), ('leaf', 20, 162, True), ('fallen', 84, 160, False), ('broad', 52, 162, True), ('boat', 184, 165, True),
        ('sole', 132, 163, False), ('mitt', 244, 163, False), ('raft', 284, 163, False), ('gull', 356, 166, False),
        ('long', 386, 163, True), ('ray', 438, 165, False), ('last', 482, 170, True), ('whale', -42, 178, True),
        ('hook', 14, 176, False), ('table', 62, 181, False), ('keel', 146, 180, True), ('stair', 190, 178, False),
        ('spur', 198, 173, False), ('notch', 229, 169, True),
        ('frond', 251, 180, False), ('moth', 286, 185, True), ('purse', 352, 182, False), ('fin', 386, 181, True),
        ('cap', 428, 182, False), ('husk', 466, 182, False), ('eaves', -28, 195, True), ('crown', 40, 192, False),
        ('wing', 112, 196, False), ('slab', 164, 197, False), ('fan', 206, 201, False), ('boat', 236, 196, False),
        ('tooth', 304, 200, False), ('trowel', 340, 198, True), ('bud', 380, 198, True), ('sole', 404, 195, True),
        ('spoon', 474, 194, False), ('step', -38, 208, False), ('oval', 12, 206, False), ('lip', 98, 210, False),
        ('shield', 128, 209, True), ('gull', 188, 209, True), ('heel', 222, 211, True), ('raft', 278, 209, True),
        ('scale', 350, 208, False), ('mitt', 440, 209, True), ('fin', 488, 206, True))
# seen only in the holes between those
UNDER_WEST = (('crown', 306, 174, True), ('whale', 375, 206, True), ('stair', 441, 192, True), ('cap', 264, 172, True),
              ('low', 135, 188, False), ('long', -3, 196, False), ('mitt', 33, 172, True), ('wing', 354, 192, True), ('leaf', 225, 192, False),
              ('step', 237, 208, True), ('ray', 159, 176, True), ('notch', 378, 172, False), ('purse', 90, 196, True),
              ('frond', 489, 196, True), ('spade', 36, 210, True), ('last', 234, 176, False))
EAST = (('broad', 1118, 163, False), ('mitt', 1200, 164, True), ('boat', 1238, 164, False), ('sole', 1296, 165, True),
        ('shield', 1160, 178, False), ('long-stone', 1108, 187, False), ('table', 1212, 181, True), ('moth', 1294, 181, False), ('slab', 1090, 203, True),
        ('crown', 1130, 193, False), ('flat-stone', 1226, 188, False), ('keel', 1228, 199, False), ('gull', 1276, 196, False), ('long', 1306, 192, True),
        ('raft', 1160, 207, False), ('frond', 1250, 209, True), ('hook', 1284, 206, True), ('last', 1346, 200, False),
        ('purse', 1262, 169, False))
UNDER_EAST = (('whale', 1179, 192, False), ('slab', 1281, 176, False), ('heel', 1197, 172, False), ('stair', 1260, 194, False),
              ('husk', 1239, 176, False), ('moth', 1143, 184, True), ('crumb', 1329, 210, False), ('spoon', 1122, 210, False),
              ('tip', 1092, 198, True), ('spade', 1092, 176, True))
ENDS = (-48, 1452)
# how far into the length by the water its own plates are laid along, and how far the last ones of the west reach over it
ALONG, REACH = 120, 26
FIRST_EAST = PAST - ALONG
# the length after the water's: from its second offset on it has the plates and stones of the one after it as well, or one that lies
# over the join is cut there
CART = (920, 1092)
# the last pool: its offsets and the row its water begins on
LAST, SURFACE = (1351, 1449), 176
# the piers of the old landing, and the rows of the bank their feet are behind
PIERS, FEET = (-24, 88), 16
PIECES = {'west': (ENDS[0], 232 + OVER), 'weir': (232, FIRST + REACH), 'road': (PAST, 1284 + OVER), 'stair': (1284, ENDS[1])}


def west():
    return laid((*WEST, *BEFORE), ENDS[0], FIRST + ALONG, ramp(), (*UNDER_WEST, *UNDER_IT))


def without_chinks(art):
    """Water that is seen through a gap of one column in a plate's edge is a speck in dry mud: the mud at its left goes on there."""
    mask = solid(art)
    chink = ~mask & moved(mask, 1, 0) & moved(mask, -1, 0)

    return np.where(chink[..., None], np.roll(art, 1, 1), art)


@cache
def east():
    return without_chinks(laid((*PAST_IT, *FILLED, *EAST), FIRST_EAST, ENDS[1], ramp(), UNDER_EAST))


def cart():
    on = with_water()[:, CART[0] - FIRST:].copy()
    on[:, CART[1] - CART[0]:] = east()[:, CART[1] - FIRST_EAST:PAST - FIRST_EAST]

    return on


def by_the_water():
    """Up to the last pool its water is in the bank's own picture, as by the other one."""
    out = east().copy()
    part = out[SURFACE - TOP:, LAST[0] - ROOM - FIRST_EAST:LAST[0] + OVER - FIRST_EAST]
    clear = part[..., 3] == 0
    part[clear] = near()[0][POOL_ROW:][:len(part), :part.shape[1]][clear]

    return out


if __name__ == '__main__':
    for piece, (left, right) in PIECES.items():
        length, first = (west(), ENDS[0]) if left < FIRST else (by_the_water(), FIRST_EAST)
        kept(f'painted-lip-{piece}', length[:, left - first:right - first])
    kept('painted-lip-cart', cart())
    left, right = PIERS
    kept('landing-mud', west()[:FEET, left - ENDS[0]:right - ENDS[0]])
