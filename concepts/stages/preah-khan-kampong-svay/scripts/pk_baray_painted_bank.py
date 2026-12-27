"""The bank he rides along by the last water (`baray/painted-lip-*`): large thin plates of dried mud close together, those of the
scene's own near corners, each cut out whole, a few small ones of `baray-things` at their foot, and that sheet's clay in the cracks
between them (`pk_baray_painted_laid.py`). What of it stands before the wading bull is `baray/tongue-feet`.

    ~/flux3-env/bin/python pk_baray_painted_bank.py
"""
from functools import cache

from pk_baray_painted_laid import TOP, laid
from pk_baray_painted_tones import kept
from pk_baray_painted_water import near
from pk_sheet import palette_of

# its offsets in the zone
FIRST, PAST = 504, 1112
# the plates, the farthest first: the offset and the row of each, and whether it is turned over. Those of the scene lie to each
# other as they are painted. Wherever he looks at the bank from none of them is seen twice the same way round
BEFORE = (('table', 500, 164, True), ('broad', 582, 163, False), ('crown', 506, 176, False), ('low', 625, 178, False),
          ('oval', 610, 178, True), ('shield', 649, 173, False), ('wing', 568, 178, False), ('table', 644, 186, False),
          ('eaves', 512, 198, False),
          ('whale', 588, 191, False), ('slab', 640, 199, False), ('lip', 679, 199, False), ('tip', 713, 197, False),
          ('fin', 604, 206, False), ('step', 704, 206, False), ('cap', 566, 206, False))
PAST_IT = (('cap', 953, 160, True), ('leaf', 1002, 163, True), ('eaves', 1040, 164, True), ('heel', 906, 172, True),
           ('stair', 922, 166, True), ('fin', 983, 170, True), ('raft', 1008, 177, False), ('long', 1078, 180, False),
           ('boat', 879, 185, False), ('bud', 978, 186, False),
           ('crown', 936, 189, False), ('hook', 1002, 191, False), ('wing', 1048, 193, True), ('crumb', 868, 199, False),
           ('notch', 892, 201, True), ('scale', 924, 207, True), ('hook', 846, 208, True), ('oval', 990, 206, False),
           ('whale', 1028, 208, True), ('slab', 1090, 203, True))
# and before the gaps that were left in the bank's far edge
FILLED = (('leaf', 1072, 168, False), ('purse', 1097, 171, True), ('ray', 1106, 180, True))
# and those that are seen in the holes on both sides of the last water
UNDER_IT = (('spur', 498, 176, True), ('fan', 519, 208, True), ('hook', 544, 190, True), ('crumb', 549, 176, True))
# the pool's own water covers the bull's legs between these offsets, from this row down
POOL, WATER, ROOM = (701, 911), 174, 40
# east of the pool the isle's likeness on the water would lie on the bank as well: this stretch of it is laid over that
BESIDE = (911, 960)
# two pieces that only touch part by a hair when a hard blow zooms the picture: each goes on so far under the next
OVER = 2
PIECES = {'isle': (504, 696 + OVER), 'pool': (696, 920 + OVER)}
COLOURS = 44


@cache
def ramp():
    """The colours of the whole bank: those of its length by the last water."""
    return palette_of([laid((*BEFORE, *PAST_IT), FIRST, PAST, black=(FIRST, PAST))], COLOURS)


@cache
def bank():
    """The length by the last water."""
    return laid((*BEFORE, *PAST_IT, *FILLED), FIRST, PAST, ramp(), UNDER_IT)


def with_water():
    """The front water ends where the bull steps in: from there to the mud it is in the bank's own picture."""
    out, still = bank().copy(), near()[0][WATER:]
    for left, right in ((POOL[0] - ROOM, POOL[0] + OVER), (POOL[1] - OVER, POOL[1] + ROOM)):
        part = out[WATER - TOP:, left - FIRST:right - FIRST]
        clear = part[..., 3] == 0
        part[clear] = still[:, :right - left][clear]

    return out


def feet(left, right):
    """The bank between two offsets, from the row the pool's water begins on."""
    out = bank()[:, left - FIRST:right - FIRST].copy()
    out[:WATER - TOP] = 0

    return out


if __name__ == '__main__':
    for piece, (left, right) in PIECES.items():
        kept(f'painted-lip-{piece}', with_water()[:, left - FIRST:right - FIRST])
    kept('tongue-feet', feet(POOL[0] - OVER, POOL[1] + OVER))
    kept('tongue-east', feet(BESIDE[0] - OVER, BESIDE[1]))
