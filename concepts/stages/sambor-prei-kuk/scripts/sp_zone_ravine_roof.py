"""The old city's highest roof as the Ravine first sees it, far off over the scrub (`ravine-far-roof.png`): a
stepped brick tower in the haze for the top of the gorge's mesa (`sp_zone_ravine_mesa.py`), its doorway open and dark, and in
that dark two amber eyes that look, shut and look again (`ravine-eyes.png`, frames side by side).
"""
import numpy as np

from sp_layers_west_kit import image

WIDE, TALL, MIDDLE = 26, 41, 13
LIT, MID, SHADE, JOINT = (222, 204, 178), (178, 180, 172), (134, 160, 168), (114, 142, 152)
DRY, BUSH = (176, 166, 122), (132, 146, 128)
DARK, DEEP = (48, 72, 86), (34, 52, 66)
# (rows, half its width) of each step from the crown down; the last is its body
TIERS = [(2, 2), (3, 4), (3, 6), (4, 7), (4, 9), (5, 11), (16, 10)]
# the doorway's columns and rows
DOOR = (MIDDLE - 4, 24, MIDDLE + 3, 37)
# (rows, half its width) of each step from the crown down; the last is its body
TIERS = [(2, 2), (3, 4), (3, 6), (4, 7), (4, 9), (5, 11), (16, 10)]
# the doorway's columns and rows
DOOR = (MIDDLE - 4, 24, MIDDLE + 3, 37)
# the mesa's first row, its cap eight under it: the tower's foot stands behind its broken edge
CAP = 28
# (rows, half its width) of each step from the crown down; the last is its body
TIERS = [(2, 2), (3, 4), (3, 6), (4, 7), (4, 9), (5, 11), (16, 10)]
# the doorway's columns and rows
DOOR = (MIDDLE - 4, 24, MIDDLE + 3, 37)
# the mesa's cap, and how far left of its middle the tower stands
CAP, OFF = 38, 6
EYE, EMBER = np.array((255, 196, 92), float), np.array((230, 134, 46), float)
# how open the eyes are in each frame
LOOKS = (1, 1, 1, 0.7, 1, 1, 1, 1, 0.5, 0, 0.5, 1)


def tier(values, top, tall, half):
    left, right = MIDDLE - half, MIDDLE + half
    for y in range(top, top + tall):
        for x in range(left, right):
            share = (x - left) / (right - left)
            colour = LIT if share < 0.3 else MID if share < 0.62 else SHADE
            # a lip over each step, the shade it throws, a course every third row of the body
            if y == top:
                colour = LIT if share < 0.7 else MID
            elif y == top + tall - 1 and tall < 10 or tall > 10 and (y - top) % 3 == 2 and (x + y) % 5 != 0:
                colour = JOINT if share > 0.45 else MID

            values[y, x] = (*colour, 255)


def footing(values):
    """dry scrub and a fallen block or two where it stands on the rock, so no ruled line parts them"""
    for x, tall in enumerate((1, 2, 2, 1, 2, 3, 2, 1, 1, 0, 0, 0, 0, 0, 0, 1, 2, 1, 1, 3, 2, 2, 3, 2, 1, 1)):
        for up in range(tall):
            values[TALL - 4 - up, x] = (*(DRY if up == tall - 1 and x < 15 else BUSH), 255)

        for down in range(1 + x % 3):
            values[TALL - 3 + down, x] = (*(LIT if x < 12 else MID), 255)


def far_roof():
    values = np.zeros((TALL, WIDE, 4), float)
    y = 0
    for tall, half in TIERS:
        tier(values, y, tall, half)
        y += tall

    # its crown broken and grown over
    values[0:2, MIDDLE:MIDDLE + 3] = 0
    for x, top, long in ((MIDDLE - 1, 0, 2), (MIDDLE + 5, 3, 3), (MIDDLE - 7, 8, 2), (MIDDLE + 9, 12, 3)):
        values[max(0, top - 1):top + long, x] = (*DRY, 255)

    left, top, right, bottom = DOOR
    values[top:bottom, left:right] = (*DARK, 255)
    values[top:top + 2, left:right] = (*DEEP, 255)
    values[top - 2, left - 1:right + 1] = (*LIT, 255)
    values[top - 1, left - 1:right + 1] = (*JOINT, 255)
    footing(values)

    return image(values)


def ember(share):
    return (*(np.array(DARK) * (1 - share) + EMBER * share), 255)


def eyes():
    """each frame as wide as the doorway: laid over its dark"""
    wide = DOOR[2] - DOOR[0]
    out = np.zeros((3, wide * len(LOOKS), 4), float)
    for i, look in enumerate(LOOKS):
        frame = out[:, i * wide:(i + 1) * wide]
        for x in (1, 5) if look else ():
            frame[1, x] = ember(look * 0.8)
            if look > 0.6:
                frame[1, x, :3] = EYE * look
                frame[1, x + (1 if x < 3 else -1)] = ember(0.4 * look)
                frame[0, x] = frame[2, x] = ember(0.22 * look)

    return image(out)
