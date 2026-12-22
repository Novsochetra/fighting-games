"""One full hemp sack, lying or stood on its end, pixel by pixel: what `sp_sacks.py` heaps."""
import numpy as np

from sp_basket import outlined

# from the shade side to the lit one
HEMP = np.array([(34, 48, 58), (54, 66, 70), (88, 84, 74), (128, 98, 64), (162, 122, 76), (190, 150, 96), (222, 186, 128)], float)
# the two lines woven into the cloth across its middle, the mark that it is a sack and no stone
BAND = np.array([(44, 38, 46), (52, 42, 48), (72, 48, 48), (104, 58, 46), (134, 72, 50), (152, 84, 56), (178, 104, 68)], float)
TWINE = (122, 76, 50)
# half the width of an upright one's gathered mouth and its neck, row by row
NECK = (3, 2.4, 1.8, 1, 1)


def tone_at(across, down):
    """how lit a full bag is where it has turned so far from the eye, each way from -1 to 1"""

    return 5.2 - 2.5 * max(0, across + 0.1) - 2.2 * max(0, down + 0.15) - 0.9 * max(0, -across - 0.75)


def folds(across, down):
    """creases drawn in from the bag's two ends, each a dark line with its lit lip over it"""
    end = abs(across)
    if end < 0.4:
        return 0

    spread = down / max(0.2, 1.1 - end)
    nearest = min((abs(spread - at), at) for at in (-1.1, 0.1, 1.2))
    if nearest[0] < 0.17:
        return -1.5

    return 0.5 if 0 < nearest[1] - spread < 0.6 else 0


def bag(values, box, sag=0.0):
    """`box` is its left, its top, how wide and how tall; `sag` how much its middle has sunk"""
    left, top, wide, tall = box
    for x in range(wide):
        across = 2 * (x + 0.5) / wide - 1
        half = tall / 2 * (1 - abs(across) ** 4) ** 0.4
        middle = top + tall / 2 + sag * (1 - across ** 2)
        for y in range(int(np.ceil(middle - half - 0.5)), int(np.floor(middle + half - 0.5)) + 1):
            down = (y + 0.5 - middle) / (tall / 2)
            if 0 <= y < values.shape[0] and 0 <= left + x < values.shape[1]:
                edge = 1.6 if y + 1 > middle + half - 0.5 else 0
                tone = tone_at(across, down) + folds(across, down) - edge
                # the lines bow outward with the bag's round
                line = round(x + (down ** 2) * 1.4 - wide * 0.5)
                values[y, left + x] = (*(BAND if line in (-1, 2) else HEMP)[int(np.clip(round(tone), 0, 6))], 255)

    ears(values, box, round(sag * 0.3))


def ears(values, box, lower):
    """the four corners of the cloth stick out past what fills it, the seam's twine between them"""
    left, top, wide, tall = box
    for x, tone in ((left - 1, 5), (left + wide, 2)):
        inward = 1 if x < left else -1
        for y, up in ((top + 1 + lower, -1), (top + tall - 2 + lower, 1)):
            put(values, x + inward, y, HEMP[tone])
            put(values, x, y, HEMP[tone - (up > 0)])
            put(values, x + inward, y + up, HEMP[tone - 1])

        for y in range(top + 3 + lower, top + tall - 3 + lower, 2):
            put(values, x + inward, y, TWINE)


def put(values, x, y, colour):
    if 0 <= y < values.shape[0] and 0 <= x < values.shape[1]:
        values[y, x] = (*colour[:3], 255)


def laid(values, box, sag=0.0):
    """over what lies there already, with its own dark edge"""
    one = np.zeros_like(values)
    bag(one, box, sag)
    outlined(one)
    shown = one[..., 3] > 0
    values[shown] = one[shown]


def upright(values, x, foot):
    """one stood on its end, its neck tied"""
    one = np.zeros_like(values)
    for row in range(17):
        half = NECK[row] if row < len(NECK) else min(6.4, 1.2 + (row - 4) * 1.1)
        for i in range(round(x - half), round(x + half) + 1):
            # its mouth is gathered, open between the pleats
            if row == 0 and (i - x) % 2:
                continue

            across = (i - x) / half
            tone = 5 - 2.6 * max(0, across + 0.15) - 1.4 * max(0, row / 17 - 0.55)
            crease = -1.3 if row in range(5, 10) and (i - x) * 2 % 5 == 1 else 0
            put(one, i, foot - 16 + row, HEMP[int(np.clip(round(tone + crease), 0, 6))])

    for i in range(-1, 2):
        put(one, x + i, foot - 13, TWINE)

    outlined(one)
    shown = one[..., 3] > 0
    values[shown] = one[shown]
