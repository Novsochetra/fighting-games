"""What a raiders' cart carries, on its box and on the floor over that, and how a piece of it lies loose or broken once the
cart has gone over: the painted pots, or the sacks and baskets of the second one.
"""
import numpy as np

from pk_boats_lib import blank, cut, mask_of, over, ringed
from pk_boats_wares import RICE, basket, burst, sack

# where the painting's corner lies on the canvas of the carts
ORIGIN = (4, 64)
SIZE = (264, 220)
# the row of the box's edge the load stands behind, and of the floor over it
EDGE, FLOOR = 84, 38
JAR, SHARDS = (92, 66, 116, 83), ((0, 7), (2, 9), (5, 8), (9, 10), (13, 7), (17, 9), (21, 8), (24, 9))


def rounded(pot, width):
    """The cart's side hid the foot of it: rounded, and the plank's corner beside it left out."""
    for up, narrow in enumerate((5, 3, 1)):
        row = pot[pot.shape[0] - 1 - up]
        row[:narrow] = 0
        row[width - narrow:] = 0

    return pot


class Pots:
    """A clay pot and a pale one, as they were painted, and a coil of rope from the floor over them."""

    # they and the coil are in the painting of the cart
    painted = True
    bays = ((54, 82), (92, 118))
    high = ()

    def __init__(self, cells):
        self.cells = cells

    def lay(self, out, which=0):
        cell = self.cells[which]
        outline = [(54, 66), (82, 66), (82, 84), (54, 84)], [(92, 66), (116, 66), (116, 84), (92, 84)]
        part = cut(cell, mask_of(cell.shape, *outline))
        posts = np.zeros(part.shape[:2], bool)
        posts[:, 82:92] = True
        over(out, cut(part, ~posts), *ORIGIN)

    def lay_over(self, out):
        """Nothing stands on the floor over the pots."""

    def laid(self, box):
        left, top, right, foot = box
        canvas = blank(*SIZE)
        self.lay(canvas)

        return canvas[ORIGIN[1] + top:ORIGIN[1] + foot, ORIGIN[0] + left:ORIGIN[0] + right].copy()

    def loose(self, which):
        left, right = self.bays[which]
        pot = rounded(self.laid((left, 64, right, 83)), right - left)

        return ringed(np.pad(pot, ((1, 1), (1, 1), (0, 0))))

    def fallen(self):
        """The one that goes over the tail."""
        return ringed(np.pad(rounded(self.laid(JAR), 21), ((1, 1), (1, 1), (0, 0))))

    def broken(self):
        """The foot of the pale jar, its rim in teeth, and a piece of its side beside it."""
        pot = self.laid(JAR)
        for (column, rim), (after, _) in zip(SHARDS, (*SHARDS[1:], (99, 0))):
            pot[:rim, column:after] = 0
        pot = rounded(pot, 21)
        shard = pot[9:15, 4:13].copy()
        for i in range(3):
            shard[i, :3 - i] = 0
            shard[-1 - i, 9 - 2 + i:] = 0
        out = blank(40, 20)
        over(out, pot, 1, 2)

        return ringed(over(out, shard, 27, 13))


class Sacks:
    """Three sacks and a basket of rice in the box, two baskets on the floor over them."""

    painted = False
    bays = ((41, 82), (92, 122))

    def __init__(self, _cells):
        # each with its left column and the row its foot stands on, the far ones first
        self.low = [(sack(21, 18, 3), 51, EDGE + 1), (sack(22, 17, 1), 41, EDGE + 4), (sack(20, 15, 2, RICE), 61, EDGE + 5),
                    (basket(26, 15, 2, lid=False), 93, EDGE + 5)]
        self.high = [(basket(24, 14, 1), 52, FLOOR + 1), (sack(19, 15, 4), 93, FLOOR + 1), (basket(18, 11, 4), 111, FLOOR + 1)]

    def lay(self, out, which=0):
        box = blank(*SIZE)
        self.set_down(box, self.low)
        # the box's side is in front of their feet
        box[ORIGIN[1] + EDGE:] = 0
        over(out, box)

    def lay_over(self, out):
        self.set_down(out, self.high)

    @staticmethod
    def set_down(out, pieces):
        for piece, left, foot in pieces:
            over(out, piece, ORIGIN[0] + left, ORIGIN[1] + foot - piece.shape[0])

    def loose(self, which):
        return self.low[1 + which][0]

    def fallen(self):
        return self.loose(1)

    def broken(self):
        split = burst(22, 5)

        return np.pad(split, ((20 - split.shape[0], 0), (0, 0), (0, 0)))
