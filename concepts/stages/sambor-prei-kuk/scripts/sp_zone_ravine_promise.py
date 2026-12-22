"""The next place seen from the Ravine's last screens (`ravine-fig-far.png`): the fig ruin's tower, very small, on a low
mesa of the gorge: bare brick, its crown come down on the side away from the sun, everything gone pale in the heat.
"""
import numpy as np

from sp_layers_west_kit import image
from sp_zone_ravine_promise_land import land

WIDE, TALL, MIDDLE = 122, 73, 57
# the row its foot stands on, a little behind the mesa's edge
FOOT = 56
LEAF = [(196, 198, 158), (168, 180, 148), (136, 162, 152), (116, 148, 152)]
# earth-brown brick in the haze from its sunlit corner to the side it turns away, then the joints of each
BRICK = np.array([(226, 180, 128), (206, 152, 102), (182, 128, 88), (122, 132, 130), (98, 122, 132)], float)
JOINT = np.array([(192, 138, 94), (168, 116, 80), (146, 102, 76), (102, 116, 122), (84, 108, 120)], float)
LEDGE, UNDER, DOOR, FRAME = (238, 214, 168), (128, 112, 98), (86, 106, 114), (230, 216, 180)
# the raw heart of the wall where the crown broke off
CORE = np.array([(150, 104, 78), (124, 98, 84), (104, 108, 110)], float)
# (first row, half its width, whether a ledge juts out over it) of each storey from the top down
STOREYS = [(4, 7, False), (19, 9, True), (31, 11, True), (52, 13, True)]
# the broken crest, by column from the middle: the first row of brick that is left there
CREST = [(-13, 9), (-7, 8), (-6, 6), (-4, 5), (-3, 8), (-1, 14), (0, 13), (2, 17), (4, 20), (5, 19), (6, 24), (8, 26), (9, 28), (10, 31)]
# how far down from the crest its heart lies open
OPEN = 5
STRAW = [(214, 196, 132), (178, 168, 116)]
TUFTS = [(0, 13, 2), (3, 17, 2), (8, 26, 2), (-10, 19, 2), (-9, 19, 3)]
RUBBLE = [(13, 55, 3), (17, 56, 2), (-16, 56, 2), (21, 57, 2)]


def crest_at(x):
    return next((row for at, row in reversed(CREST) if x >= at), CREST[0][1])


def turned_at(x, half):
    """which of the five tones a column of the wall has: the corner toward the sun first"""
    share = (x + half) / (2 * half)

    return 0 if share < 0.16 else 1 if share < 0.46 else 2 if share < 0.66 else 3 if share < 0.86 else 4


def tone_of(x, y, spot, chance):
    half, first = spot
    step = turned_at(x, half)
    if x > -4 and y - crest_at(x) < OPEN - (x * 5) % 3:
        return CORE[min(2, max(0, step - 2 + (y + x) % 2))]

    row = y - first
    if row % 3 == 2 or (x + (row // 3) * 4) % 7 == 0:
        return JOINT[step]

    return JOINT[min(4, step + 1)] if chance.random() < 0.07 else BRICK[step]


def ledge(values, first, half):
    """between two storeys, a stone gone from it here and there, its shade on the wall under it"""
    for x in range(-half - 1, half + 1):
        if first < crest_at(min(x, half - 1)) or (x * 7 + first) % 11 == 0:
            continue

        lit = turned_at(x, half + 1) < 3
        values[first, MIDDLE + x] = (*(LEDGE if lit else BRICK[3]), 255)
        values[first + 1, MIDDLE + x] = (*(BRICK[1] if lit else BRICK[4]), 255)
        if abs(x + 0.5) < half:
            values[first + 2, MIDDLE + x] = (*(UNDER if lit else JOINT[4]), 255)


def storey(values, at, chance):
    first, half, ledged = STOREYS[at]
    foot = STOREYS[at + 1][0] if at + 1 < len(STOREYS) else FOOT
    for y in range(first, foot):
        for x in range(-half, half):
            if y >= crest_at(x):
                values[y, MIDDLE + x] = (*tone_of(x, y, (half, first), chance), 255)

    if ledged:
        ledge(values, first, half)


def door(values):
    values[42:53, MIDDLE - 3:MIDDLE + 2] = (*FRAME, 255)
    values[43:53, MIDDLE - 2:MIDDLE + 1] = (*DOOR, 255)
    values[41, MIDDLE - 4:MIDDLE + 3] = (*LEDGE, 255)
    # the storey over it has a blind niche of the same stone
    values[24:30, MIDDLE - 3:MIDDLE + 1] = (*JOINT[1], 255)
    values[24, MIDDLE - 3:MIDDLE + 1] = (*LEDGE, 255)


def growth(values):
    for x, row, tall in TUFTS:
        for up in range(tall):
            values[row - 1 - up, MIDDLE + x + (up > 1)] = (*STRAW[int(up == 0)], 255)

    for x, row, wide in RUBBLE:
        values[row - 1, MIDDLE + x:MIDDLE + x + wide] = (*BRICK[1], 255)
        values[row, MIDDLE + x:MIDDLE + x + wide + 1] = (*JOINT[3], 255)


def scrub(values, chance):
    """it stands in dry wood, so its foot is no ruled line on the rock"""
    for x in range(MIDDLE - 19, MIDDLE + 20):
        out = abs(x - MIDDLE) / 20
        tall = round((5 - 3 * out) * chance.uniform(0.5, 1.2)) + 2
        for up in range(max(0, tall)):
            step = (tall - up) / 4 + (x > MIDDLE) * 0.5
            values[FOOT + (x * 3 // 4) % 2 - up, x] = (*LEAF[int(np.clip(step, 0, 3))], 255)


def fig_far():
    values = np.zeros((TALL, WIDE, 4), float)
    land(values, MIDDLE, FOOT - 1)
    chance = np.random.default_rng(4)
    for at in range(len(STOREYS)):
        storey(values, at, chance)

    door(values)
    scrub(values, chance)
    growth(values)

    return image(values)
