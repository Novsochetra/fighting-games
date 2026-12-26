"""The fisher's hut over the reed terrace, whole out of its painting (`rework/e-hut`). Its legs are shorter
there than the terrace is deep, so each stands a stretch of its own pole longer."""
import numpy as np
from PIL import Image

import np_zone_edge_stone as stones
from np_art import graded, pieces
from np_zone_edge_kit import blank

WIDTH = 134
WEATHERED = dict(multiply=(1.02, 1.02, 0.86), saturation=0.85)
# the picture's size and the row of its porch that is walked on
SIZE, WALK = (118, 100), 52
# the columns each leg keeps to, the rows of its bare pole under the braces, and the row it ends on
LEGS = [(5, 19), (34, 47), (66, 78), (96, 109)]
POLE, FOOT = (67, 74), 80
# under the water a pole is wet and green
WET, ALGAE = 9, np.array((0.62, 0.74, 0.6))


def painted():
    whole = max(pieces(stones.cut('e-hut', WIDTH, 32), smallest=300), key=lambda one: one.width)

    # one dark pixel stands alone over the ridge
    return whole.crop((0, 1, *whole.size))


def porch(house):
    """The first and last column of the row of boards that is walked on."""
    solid = np.nonzero(np.asarray(house)[WALK + 2, :, 3])[0]

    return solid[0], solid[-1]


def middle(row):
    columns = np.nonzero(row[:, 3])[0]

    return int(round(columns.mean())) if len(columns) else 0


def lengthened(leg, rows):
    """The leg with its bare pole once and again, each stretch set on where the one above it ends."""
    first, last = POLE
    taken = list(range(0, last)) + [first + i % (last - first) for i in range(rows)] + list(range(last, FOOT))
    out, aside = np.zeros((len(taken), leg.shape[1], 4), np.uint8), 0
    for i, row in enumerate(taken):
        if i and row != taken[i - 1] + 1:
            aside += middle(leg[taken[i - 1]]) - middle(leg[row])

        out[i] = np.roll(leg[row], aside, axis=0)

    out[-WET:, :, :3] = (out[-WET:, :, :3] * ALGAE).round()

    return out


def hut():
    house = graded(painted(), **WEATHERED)
    left, right = porch(house)
    aside = (SIZE[0] - left - right - 1) // 2
    pixels = np.asarray(house)
    out = blank(*SIZE)
    out.alpha_composite(house.crop((0, 0, house.width, POLE[0])), (aside, 0))
    for start, end in LEGS:
        leg = Image.fromarray(lengthened(pixels[:FOOT, start:end], SIZE[1] - FOOT))
        out.alpha_composite(leg.crop((0, POLE[0], *leg.size)), (aside + start, POLE[0]))

    return out


PICTURES = {'decks/npEdgeHut96': hut}
