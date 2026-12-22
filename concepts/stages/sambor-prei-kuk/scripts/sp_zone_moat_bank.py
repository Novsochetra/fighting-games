"""The far shore of the moat, the turf the near walls and towers stand on (`moat-near`, by sp_layers_west_moat.py): a
low bank of earth under grass, drawn blade by blade. Its top is the grass's own, never a ruled line; olive, straw and
rust run into one another blade by blade over a hand's breadth, never at one column; it goes down cool to the water.
"""
import numpy as np

from sp_layers_west_kit import image
from sp_zone_raft_bushes import put, tone_of

# this depth's air is in them already: blue-teal shade to the sun on them
OLIVE = [(56, 76, 78), (74, 88, 76), (96, 104, 76), (124, 126, 84), (152, 148, 98), (182, 172, 118)]
STRAW = [(64, 78, 78), (94, 90, 74), (128, 112, 80), (160, 138, 92), (190, 166, 112), (214, 194, 142)]
RUST = [(60, 74, 78), (88, 80, 74), (112, 88, 74), (136, 100, 78), (160, 120, 88), (188, 150, 108)]
EARTH = [(46, 66, 74), (58, 72, 76), (76, 80, 78), (98, 90, 78), (122, 104, 84)]
STONE = [(62, 82, 88), (92, 106, 106), (128, 134, 124), (166, 166, 146), (200, 196, 168)]
# rows of open air kept over the turf for its tallest blades
AIR = 7


def drift(width, every, rng):
    """a slow wave from 0 to 1 along the bank, with no two of its hills alike"""
    knots = rng.uniform(0, 1, width // every + 3)

    return np.interp(np.arange(width), np.arange(len(knots)) * every, knots)


def earth(out, line, rng):
    """what shows under the turf: lying streaks, each lit a little on its left, cooler row by row"""
    height, width = out.shape[:2]
    for y in range(AIR, height):
        x = 0
        while x < width:
            long, tone = int(rng.integers(3, 13)), 3.1 - (y - AIR) * 0.3 + rng.normal(0, 0.6)
            for column in range(x, min(width, x + long)):
                if y >= line[column]:
                    put(out, column, y, tone_of(EARTH, tone + (column == x) * 0.8))

            x += long


def blades(out, line, rng):
    """turf in tufts: each leans, its middle blades the tallest, its left ones in the sun; the kind of grass is drawn
    lot by lot from how dry the bank is there"""
    width = out.shape[1]
    dry, red = drift(width, 58, rng), drift(width, 83, rng)
    x = 0
    while x < width:
        wide, tall = int(rng.integers(3, 8)), rng.uniform(1.5, 6.5) * (0.7 + 0.5 * rng.random())
        near = min(width - 1, x)
        ramp = RUST if rng.random() < red[near] ** 2 * 0.5 else STRAW if rng.random() < dry[near] else OLIVE
        lean, base = rng.choice([-0.35, 0.2, 0.35]), 2.9 + rng.normal(0, 0.4)
        for i in range(wide):
            u = (i + 0.5) / wide * 2 - 1
            high = max(1, round(tall * (1 - u * u * 0.8) * rng.uniform(0.6, 1.1)))
            foot = line[min(width - 1, x + i)] + int(rng.integers(1, 5))
            for step in range(high + 3):
                share = step / (high + 3)
                put(out, round(x + i + lean * step * share), foot - step, tone_of(ramp, base - 1.7 + share * 2.6 - u * 0.7))

        x += max(2, wide - 2)


def stones(out, line, spots):
    """half sunk in the turf: a pale crown, its far side teal"""
    for x, half, tall in spots:
        for dx in range(-half, half + 1):
            high = round(tall * (1 - (dx / (half + 0.6)) ** 2) ** 0.5)
            for step in range(high):
                tone = 2.4 + (step >= high - 1) * 1.5 - dx / half * 1.2 - (step == 0) * 1.2
                put(out, x + dx, line[min(out.shape[1] - 1, max(0, x + dx))] + 2 - step, tone_of(STONE, tone))


def far_bank(width, tall, seed=6):
    """`tall` rows of bank with AIR over it"""
    rng = np.random.default_rng(seed)
    out = np.zeros((tall + AIR, width, 4))
    line = np.rint(AIR + drift(width, 21, rng) * 3).astype(int)
    earth(out, line, rng)
    spots = [(int(x), int(rng.integers(3, 7)), int(rng.integers(3, 6))) for x in np.cumsum(rng.integers(38, 120, width // 60)) if x < width - 8]
    stones(out, line, spots)
    blades(out, line, rng)

    return image(out)
