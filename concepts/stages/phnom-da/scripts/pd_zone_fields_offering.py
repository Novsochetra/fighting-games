"""What the farmers left at the spirit house: a plank lashed out from its post on one leg, off the path
and behind it, with three oil lamps, a bowl of marigolds and incense on it. The flames are the
scene's own (`fields-wick`), over the lamps' columns in `WICKS`."""
import numpy as np

from pd_kit_matter import noise, paint
from pd_zone_fields_props import GREY, ROPE
from pd_zone_fields_tools import blank, picture

CLAY_POT = ((214, 132, 84), (168, 88, 54), (112, 56, 40))
GOLD = ((250, 206, 92), (240, 160, 44), (196, 104, 32))
STALK, SMOULDER = (134, 72, 50), (246, 148, 70)
WIDE, TALL, SHELF = 40, 26, 13
WICKS = (15, 21, 27)


def bowl(out, left, wide, tall):
    """A clay bowl from its side: a lit rim, its body rounded in to a small foot."""
    for row in range(tall):
        inset = round(max(0, row - 1) * 0.8)
        for x in range(left + inset, left + wide - inset):
            share = (x - left) / wide
            out[SHELF - tall + row, x] = (*CLAY_POT[0 if row == 0 or share < 0.3 else 1 if share < 0.75 else 2], 255)

    return out


def marigolds(out, left):
    """A heap of flowers in the bowl, round, the lit ones on the left."""
    for dy, spots in enumerate(((3, 4, 6), (1, 2, 4, 5, 7), (0, 2, 3, 5, 6, 8), (1, 3, 4, 6, 7))):
        for x in spots:
            out[SHELF - 8 + dy, left + x] = (*GOLD[min(2, (x + dy) // 4)], 255)
    out[SHELF - 7, left + 3] = out[SHELF - 6, left + 1] = (*GOLD[0], 255)

    return out


def shelf():
    out = blank(WIDE, TALL)
    grain = noise((48, 16), (8, 1.5), 501)[:3, :WIDE] * 0.7
    out[SHELF:SHELF + 3] = paint(3.0 + grain + np.array([[1.2], [0], [-1.8]]), np.array(GREY[::-1], float))
    for i, tone in enumerate((1, 3)):
        out[SHELF + 3:, WIDE - 7 + i] = (*GREY[tone], 255)
    for row in range(4):
        out[SHELF + row - 1, 1:4] = (*ROPE[row % 2], 255)
    for x in WICKS:
        out = bowl(out, x - 2, 5, 2)
    out = marigolds(bowl(out, 30, 9, 4), 30)
    for x, tall in ((6, 9), (8, 11), (10, 8)):
        out[SHELF - tall:SHELF, x] = (*STALK, 255)
        out[SHELF - tall, x] = (*SMOULDER, 255)
    out = bowl(out, 5, 7, 3)

    return picture(out)
