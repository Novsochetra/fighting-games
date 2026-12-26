"""The end of the causeway, off the finished screen `camp-a`, whose left edge would be this many pixels into the
zone: the pier with the raiders' fire, the bay that has lost its vault, and the ferry's stage. Each part goes to
the floor the game has there."""
import numpy as np

from bm_new_front import front
from bm_new_gate import lonely_column, next_pier
from bm_new_join import boxed, joined, taller

FLOOR = 184
row = lambda rise: FLOOR - rise - 1


def pier(painted):
    # its broken left end is on the screen before
    left, right = next_pier(), boxed(painted, (0, 67), (160, 206))

    return joined(left, right, 49, lap=8)


def hanging_slab(painted):
    slab = boxed(painted, (141, 191), (136, 179))
    # its roots hang into the bay no further than a man's head
    slab[27:, :23] = 0

    return taller(slab, 40, 14)


def stage(painted):
    boards = boxed(painted, (191, 384), (172, 206))

    return joined(boards, boards, 230)


def lay(road):
    painted = front('camp')
    road.lay(hanging_slab(painted), 883, row(40) - 9)
    floor = boxed(painted, (69, 163), (179, 194))
    road.lay(joined(floor, floor, 118), 818, row(-8))
    road.lay(pier(painted), 772, row(16))
    road.lay(lonely_column(), 739, row(8))
    road.lay(stage(painted), 934, row(0))


def levelled(deck):
    # the painted boards hang a little to the right: each column goes up by as much
    columns = np.arange(deck.shape[1])
    tops = (deck[..., 3] > 0).argmax(axis=0)
    slope, start = np.polyfit(columns, tops, 1)
    even = np.zeros_like(deck)
    for x in columns:
        lift = int(round(start + slope * x))
        even[: deck.shape[0] - lift, x] = deck[lift:, x]

    return even


def crown():
    deck = levelled(boxed(front('camp'), (66, 140), (128, 181)))
    whole = joined(deck, deck, 68)

    return taller(whole, 40, 15)


def mooring():
    pillar = boxed(front('camp'), (285, 305), (137, 166))

    return taller(joined(pillar, pillar, 26, lap=8), 22, 12)
