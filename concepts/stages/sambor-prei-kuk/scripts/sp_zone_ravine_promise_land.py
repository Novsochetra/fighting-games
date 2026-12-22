"""The low mesa that the fig ruin's tower stands on, seen from the Ravine (`sp_zone_ravine_promise.py`): in the tones of
the gorge it stands in, a broken cap, a short fluted face lit from the left and blue on its right, and a skirt of
scree that thins out over the gorge's farther shelves.
"""
import numpy as np

CREAM, WARM, PEACH, ROSE = (232, 220, 188), (230, 209, 169), (222, 189, 156), (216, 164, 135)
AQUA, BLUE, DEEP, GREY, DUN = (169, 208, 211), (125, 166, 179), (104, 148, 164), (158, 162, 155), (192, 177, 150)
# (from the middle, rows under the cap's highest) of its top, from its left end to its right
TOP = [(-39, 6), (-36, 4), (-31, 3), (-30, 1), (-24, 0), (-17, 1), (-6, 0), (12, 0), (19, 1), (27, 1), (28, 3), (35, 4), (36, 6), (42, 7)]
FACE_FOOT, SKIRT = 8, 9
LEDGES = [(5, -28, -19), (4, -13, -5), (6, -3, 4), (4, 14, 21), (6, 25, 31)]
# where the face turns out of the sun, and how far on that line goes a row down the skirt
TURN, SLANT = 7, 1.6


def top_at(x):
    return next(row for at, row in reversed(TOP) if x >= at)


def buttresses(chance):
    """for each column of its face: how far it lies from the near side of its own buttress, from its far side, and
    the rows its crack goes from and to"""
    places, x = {}, TOP[0][0]
    while x <= TOP[-1][0]:
        wide = int(chance.choice((3, 5, 6, 8, 10)))
        crack = int(chance.integers(1, 4)), int(chance.integers(4, 10))
        places.update({x + i: (i, wide - 1 - i, crack) for i in range(wide)})
        x += wide

    return places


def face_tone(place, row, turned):
    near, far, (first, last) = place
    if far == 0 and first <= row < last:
        return DEEP if turned else GREY

    if turned:
        return DEEP if far == 1 and row > first else BLUE

    return WARM if near < 2 else ROSE if far < 2 else PEACH


def face(values, spot, chance):
    middle, first = spot
    places = buttresses(chance)
    for x in range(TOP[0][0], TOP[-1][0] + 1):
        top, turned = top_at(x), x > TURN + (0, 1, 1, 0, -1)[x % 5]
        foot = FACE_FOOT + (x // 5) % 3 - 1
        for row in range(top, max(top + 1, foot + 1)):
            tone = face_tone(places[x], row - top, turned)
            if row == top:
                tone = CREAM if x < TURN + 14 else DUN if x % 5 else AQUA
            elif row == top + 1 and (x * 5 // 7) % 4:
                tone = DEEP if turned else DUN

            values[first + row, middle + x] = (*tone, 255)

    # a bed that juts out of it here and there and takes the light
    for row, left, right in LEDGES:
        tones = (CREAM, DUN) if left < TURN else (AQUA, DEEP)
        for down, tone in enumerate(tones):
            values[first + row + down, middle + left + down:middle + right] = (*tone, 255)


def skirt(values, spot, chance):
    middle, first = spot
    for down in range(SKIRT):
        row, thin = first + FACE_FOOT + down, down / SKIRT
        x = TOP[0][0] - round(down * 1.7) + int(chance.integers(0, 3))
        end = TOP[-1][0] + round(down * 2.2) - int(chance.integers(0, 4))
        while x < end:
            long = int(chance.integers(3, 12))
            lit = x < TURN + SLANT * down + chance.integers(-2, 3)
            tone = (CREAM, WARM, WARM, PEACH)[int(chance.integers(0, 4))] if lit else (BLUE, BLUE, AQUA, DEEP)[int(chance.integers(0, 4))]
            for i in range(x, min(end, x + long)):
                open_ = values[row, middle + i, 3] == 0 if 0 <= middle + i < values.shape[1] else False
                if open_ and chance.random() > max(0, thin - 0.55) * 1.6:
                    values[row, middle + i] = (*tone, 255)

            x += long


def land(values, middle, first):
    """`first` is the row of the cap's highest stone"""
    chance = np.random.default_rng(21)
    face(values, (middle, first), chance)
    skirt(values, (middle, first), chance)
