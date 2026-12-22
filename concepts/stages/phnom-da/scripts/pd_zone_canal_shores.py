"""The three banks of the old canal, each broken by the water in its own way: a knoll cut off clean under its
great tree (`pd_zone_canal_knoll.py`), a dike breached so that the fields fall through it, and a bank that has
slid down on its own stakes and on a boat. Between them the shore is low. Each picture's last row is the water's."""
import numpy as np
from PIL import Image

from pd_back_water_kit import picture_of
from pd_zone_canal_earth import CLAY, earth, profile, wet_line
from pd_zone_canal_things import cane, drawn
from pd_zone_canal_wet import broken

FOAM = [(124, 146, 150), (162, 180, 180), (206, 216, 210)]
STAKE = [(52, 60, 58), (88, 90, 78), (118, 116, 96), (146, 142, 118)]
HULL = [(44, 50, 50), (72, 74, 68), (98, 97, 84), (146, 140, 116)]


# the breach on the dike's picture: its columns at the top, and the row the fields' water lies at
WIDE = 116
BREACH = (55, 66)
SPILL = 8
FALL_FRAMES = 4


def breached():
    """A dike 15 high, worn down where the fields' water has found its way over it: a notch with a wet dark
    face under it, clods of it lying in the water."""
    foot = 24
    pixels = drawn(WIDE, foot)
    tops = profile(WIDE, [(0, 7), (12, 13), (26, 12), (40, 15), (50, 18), (53, 16), (55, 14), (66, 14), (68, 16), (72, 18),
                          (86, 14), (96, 15), (110, 9), (115, 7)], 8, 0.8)
    earth(pixels, tops, foot, 15, bare=[(51, 71)])
    soaked_face(pixels, foot)
    for x, across, tall in ((45, 8, 3), (70, 8, 4), (80, 5, 2)):
        pixels[foot - tall:foot, x:x + across] = (*CLAY[2], 255)
        pixels[foot - tall, x + 1:x + across - 1] = (*CLAY[4], 255)
        pixels[foot - tall, [x, x + across - 1]] = 0

    wet_line(pixels, foot, 33)

    return picture_of(pixels)


def soaked_face(pixels, foot):
    """The clay behind the fall, darker the nearer to it, its edge as ragged as the wet has spread."""
    middle = sum(BREACH) / 2
    for row in range(SPILL + 1, foot):
        reach = 7 + (row - SPILL) * 0.25 + (row * 5 % 7) * 0.4
        for column in range(round(middle - reach), round(middle + reach) + 1):
            near = abs(column - middle) < reach - 2
            pixels[row, column, :3] = pixels[row, column, :3] * ((0.6, 0.68, 0.74) if near else (0.8, 0.85, 0.88))


# the fall's ropes from its left edge: the row each starts on under the lip, how white it runs, and the
# row under the lip where the clay throws it out
ROPES = [(2, 0, 9), (1, 1, 7), (0, 2, 8), (1, 1, 10), (0, 1, 9), (0, 2, 7), (1, 1, 6), (0, 0, 8), (1, 1, 10), (2, 0, 9)]


def spill(frame):
    """The fields' water coming over the notch: ropes of white down the wet clay that part and join, each
    broken on its own ledge and spread by it, and a fan of foam at the foot. Drawn on the dike's own
    picture, four rows past its water."""
    pixels = drawn(WIDE, 28)
    middle = (BREACH[0] + BREACH[1]) // 2
    for step, (late, white, ledge) in enumerate(ROPES):
        for row in range(SPILL + late, 24):
            down = row - SPILL
            parted = (row * 2 - frame * 5 + step * 7) % 20 < 7
            spread = round((step - 4.5) * (0.12 if down <= ledge else 0.34))
            tone = 2 if down == ledge and white else max(0, white - parted)
            if down < 2 or white == 2 or not parted:
                pixels[row, middle - 4 + step + spread] = (*FOAM[tone], 255 if down < 2 or white else 190)

    foam_fan(pixels, middle, frame)

    return picture_of(pixels)


def foam_fan(pixels, middle, frame):
    for column in range(middle - 13, middle + 18):
        reach = 1 - abs(column - middle - 1) / 17
        for row in range(22, 28):
            if broken(column + row * 5 + frame * 3, 50 + row) and reach > abs(row - 24) * 0.2 + 0.05:
                pixels[row, column] = (*FOAM[2 if row in (23, 24) else 1], 235 - abs(row - 24) * 30)


def spill_strip():
    """The fall's frames side by side, as the flow of the layer `canal-bank`."""
    return Image.fromarray(np.concatenate([np.array(spill(frame)) for frame in range(FALL_FRAMES)], 1))


def slid_block(pixels, corner, size, lean, seed):
    """A piece of the bank come down whole, its grass still on it, tipped toward the water."""
    (x, foot), (across, tall) = corner, size
    tops = np.round(tall + lean * (np.arange(across) / across - 0.5)).astype(int)
    tops[[0, -1]] -= 2
    earth(pixels[:, x:x + across], np.maximum(tops, 1), foot, seed)


def slumped():
    """The bank slid down in two steps from a bare fresh face; stakes that held it, leaning every way."""
    foot = 28
    pixels = drawn(104, foot)
    tops = profile(104, [(0, 5), (10, 14), (30, 21), (41, 20), (43, 9), (60, 5), (76, 4), (88, 9), (103, 4)], 14, 0.5)
    earth(pixels, tops, foot, 19, bare=[(36, 50)])
    for down, tone in ((0, 4), (1, 5), (2, 4), (3, 3)):
        for row in range(foot - 19 + down, foot - 8):
            pixels[row, 39 + down + (row - foot + 19) // 4] = (*CLAY[tone], 255)

    slid_block(pixels, (44, foot), (20, 11), -6, 27)
    slid_block(pixels, (61, foot), (17, 6), -4, 28)
    for start, end, thick in (((52, 27), (47, 9), 2), ((61, 27), (64, 13), 2), ((70, 27), (63, 17), 2), ((77, 27), (79, 12), 2),
                              ((84, 27), (91, 16), 2)):
        cane(pixels, [start, end], STAKE, thick, 99)

    wet_line(pixels, foot, 44)

    return picture_of(pixels)


def sunk_boat(across=40, tall=17):
    """A boat gone down by the stern against the slide: her bow up out of the water, a plank sprung."""
    pixels = drawn(across, tall)
    for x in range(across):
        share = x / (across - 1)
        rim = round(tall - 1 - 13 * share ** 1.15)
        keel = min(tall, round(rim + 3 + 8 * (1 - share ** 2.2)))
        for row in range(rim, keel):
            tone = 3 if row == rim else 2 if row == rim + 1 else 0 if row == keel - 1 or (row - rim) == 4 else 1
            pixels[row, x] = (*HULL[tone], 255)

    pixels[2:4, across - 3:across] = (*HULL[3], 255)
    cane(pixels, [(18, 9), (27, 0)], HULL, 1, 99)

    return picture_of(pixels)


def low_shore(across, tall, seed):
    """Mud hardly over the water between two banks, reeds growing out of it."""
    foot = tall + 4
    pixels = drawn(across, foot)
    middle = [(round(across * share), tall * part) for share, part in ((0.25, 0.7), (0.5, 1), (0.8, 0.6))]
    earth(pixels, profile(across, [(0, 1), *middle, (across - 1, 1)], seed, 0.6), foot, seed)
    wet_line(pixels, foot, seed)

    return picture_of(pixels)
