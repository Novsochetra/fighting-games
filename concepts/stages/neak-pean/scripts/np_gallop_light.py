"""The light of the Gallop's stretches, laid over the lake and the sky low over it: silver mist in the
drowned grove, and the sun's gold over the lotus field and before the island. Each wraps at the
screen's width and goes slowly by; its first row is row 40 of the screen."""
import numpy as np

from np_gallop_horse import LAKE
from PIL import Image

WIDE, HIGH, TOP = 384, 152, 40
HORIZON = 96
SILVER = (196, 204, 184)
CREAM, JADE = (216, 210, 180), (166, 190, 174)
GOLD, DEEP_GOLD = (240, 208, 144), (222, 178, 112)


def blank():
    return np.zeros((HIGH, WIDE, 4), np.uint8)


def lay(cell, rows, ink, alpha):
    top, foot = rows
    cell[max(0, top - TOP) : max(0, foot - TOP), :, :3] = ink
    cell[max(0, top - TOP) : max(0, foot - TOP), :, 3] = alpha


def ragged(cell, edge, ink, alpha, chance):
    """The row a step of light ends on breaks up into long dashes, as the painted lake's do."""
    for down, share in enumerate((0.75, 0.45, 0.2)):
        x = 0
        while x < WIDE:
            run = int(chance.integers(6, 26))
            row = edge + down - TOP
            if chance.random() < share and 0 <= row < HIGH:
                cell[row, x : x + run, :3] = ink
                cell[row, x : x + run, 3] = alpha

            x += run


def stroke(cell, row, along, ink, alpha):
    """One level stroke of mist, thinner over its last few pixels at both ends; it wraps."""
    first, last = along
    for x in range(first, last):
        ends = min(x - first, last - 1 - x)
        thin = 0.4 if ends < 4 else 0.7 if ends < 11 else 1
        at = cell[row - TOP, x % WIDE]
        if at[3] < alpha * thin:
            at[:] = (*ink, int(alpha * thin))


# the banks of mist over the water: the middle of each, the row it lies on, half its length, how many
# rows stand over that and hang under it, and how thick it is
BANKS = [
    (52, 99, 58, 6, 2, 128), (262, 98, 66, 5, 3, 120), (352, 102, 26, 2, 2, 90),
    (122, 113, 52, 4, 2, 96), (318, 114, 48, 3, 2, 88), (88, 130, 46, 3, 2, 60),
]


def bank(cell, chance, spot):
    """Mist lying on the lake: level strokes one over the other, cream where the sun is on its back and
    pale jade below, each with ends of its own, so it thins out and neither its foot nor its back is
    one line."""
    x, y, half, over, under, alpha = spot
    for down in range(-over, under + 1):
        away = abs(down) / ((over if down < 0 else under) + 1)
        ink = CREAM if down < 0 else SILVER if down == 0 else JADE
        reach = half * (1 - away**1.4)
        left, right = (reach * chance.uniform(0.72, 1.1) for _ in range(2))
        slid = int(chance.integers(-6, 7)) * (down != 0)
        stroke(cell, y + down, (round(x + slid - left), round(x + slid + right)), ink, alpha * (1 - 0.45 * away))
        # what has come loose of it
        if down in (-over, under):
            side = right + chance.uniform(5, 12) if chance.random() < 0.5 else -left - chance.uniform(16, 26)
            start = round(x + slid + side)
            stroke(cell, y + down, (start, start + int(chance.integers(6, 15))), ink, alpha * 0.5)


def silver(chance):
    cell = blank()
    for rows, alpha in (((58, 74), 18), ((74, 88), 36), ((88, 104), 60), ((104, 112), 38)):
        lay(cell, rows, SILVER, alpha)

    ragged(cell, 112, SILVER, 38, chance)
    lay(cell, (115, 132), SILVER, 16)
    ragged(cell, 132, SILVER, 16, chance)
    for spot in BANKS:
        bank(cell, chance, spot)

    return cell


def gold(chance):
    cell = blank()
    for rows, alpha in (((44, 58), 18), ((58, 72), 34), ((72, 86), 52), ((86, 97), 70)):
        lay(cell, rows, GOLD, alpha)

    lay(cell, (97, 108), DEEP_GOLD, 56)
    ragged(cell, 108, DEEP_GOLD, 56, chance)
    lay(cell, (111, 130), DEEP_GOLD, 34)
    ragged(cell, 130, DEEP_GOLD, 34, chance)
    lay(cell, (133, 162), DEEP_GOLD, 16)
    ragged(cell, 162, DEEP_GOLD, 16, chance)

    return cell


def main():
    Image.fromarray(silver(np.random.default_rng(12))).save(LAKE / 'np-light-silver.png')
    Image.fromarray(gold(np.random.default_rng(31))).save(LAKE / 'np-light-gold.png')


if __name__ == '__main__':
    main()
