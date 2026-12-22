"""The diggers' basket of bricks (two frames of `sprites/lake/sambor-prei-kuk-breakables.png`), drawn pixel by
pixel: round, seen flat from the side, lit from the upper left and going teal round its right side; whole with
its load heaped over the rim, then burst open on its right side with the load run out of it.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_basket.py     lays both into the sheet, nothing else
"""
import numpy as np
from PIL import Image

from sp_edge import eased

WIDE, TALL, FOOT = 48, 34, 32
INK, SHADOW = (30, 32, 38, 255), (20, 30, 38, 130)
# from the shade side to the lit one
STRAW = np.array([(50, 62, 64), (72, 72, 62), (106, 88, 62), (146, 116, 76), (182, 150, 102), (214, 186, 138)], float)
BRICK = np.array([(56, 54, 60), (92, 62, 56), (130, 80, 62), (160, 102, 76), (190, 134, 102)], float)
MOUTH = np.array([(26, 32, 38), (40, 44, 46)], float)
# half the basket's width on each row from under its rim to its foot
BELLY = [13, 13.6, 14, 14.3, 14.4, 14.4, 14.2, 13.9, 13.4, 12.8, 12, 11.2, 10.4]


def put(values, x, y, colour):
    if 0 <= y < TALL and 0 <= x < WIDE:
        values[y, x] = (*colour[:3], 255) if len(colour) == 3 else colour


def tone_at(turn):
    """how lit the round wall is where it has turned so far from the eye (-1 its left edge, 1 its right)"""

    return 4.3 - 3.1 * max(0, turn + 0.35) - 1.8 * max(0, -turn - 0.72) * 3


def weave(turn, row):
    """withies over and under the stakes, the stakes closer together where the wall turns away"""
    stake = int(np.floor(np.arcsin(np.clip(turn, -1, 1)) / 0.36 + 20))
    course = row // 2
    over = (stake + course) % 2 == 0

    return 0.35 if over and row % 2 == 0 else -0.35 if over else -1.05 if row % 2 else -0.55


def ramp(colours, tone):
    return colours[int(np.clip(round(tone), 0, len(colours) - 1))]


def wall(values, middle, top):
    for row, half in enumerate(BELLY):
        for x in range(int(np.ceil(middle - half)), int(np.floor(middle + half)) + 1):
            turn = (x - middle) / half
            put(values, x, top + row, ramp(STRAW, tone_at(turn) + weave(turn, row) - (0.8 if row < 1 or row > 11 else 0)))


def rim(values, middle, top, half):
    """a thick rolled lip, wound round slantwise"""
    for row in range(3):
        reach = half - (1 if row == 2 else 0)
        for x in range(middle - reach, middle + reach + 1):
            turn = (x - middle) / half
            wound = -1.1 if (x + row) % 4 == 0 else 0
            put(values, x, top + row, ramp(STRAW, tone_at(turn) + (0.9, 0.3, -1)[row] + wound))


def joint(values, x, y):
    """shade between two things that touch; against the air `outlined` draws the edge"""
    if 0 <= y < TALL and 0 <= x < WIDE and values[y, x, 3]:
        values[y, x] = INK


def brick(values, x, y, wide, tone, tall=4):
    """one brick lying flat, its joint of shade all round it so it stands apart from the next"""
    for row in range(-1, tall + 1):
        for i in range(-1, wide + 1):
            joint(values, x + i, y + row)

    for row in range(tall):
        for i in range(wide):
            lit = tone + (1 if row == 0 else 0) - (1 if row == tall - 1 else 0) - (0.8 if i > wide - 3 else 0)
            put(values, x + i, y + row, ramp(BRICK, lit))


def leaning(values, x, y, wide, tone):
    """a brick on the slant, one row up for every two along"""
    for i in range(-1, wide + 1):
        for row in range(-1, 5):
            joint(values, x + i, y - i // 2 + row)

    for i in range(wide):
        for row in range(4):
            put(values, x + i, y - i // 2 + row, ramp(BRICK, tone + (1 if row == 0 else 0) - (1 if row == 3 else 0)))


def outlined(values):
    solid = values[..., 3] > 0
    around = np.zeros_like(solid)
    around[1:] |= solid[:-1]
    around[:-1] |= solid[1:]
    around[:, 1:] |= solid[:, :-1]
    around[:, :-1] |= solid[:, 1:]
    values[around & ~solid] = INK


def set_apart(image):
    """a picture of the sheet with the basket's dark edge round it and its shadow under it"""
    values = np.asarray(image).astype(float)
    outlined(values)
    columns = np.flatnonzero(values[TALL - 2, :, 3])
    grounded(values, columns[0], columns[-1] - 2)

    return Image.fromarray(values.astype(np.uint8), 'RGBA')


def grounded(values, left, right):
    """the shadow it stands in, longer on the side away from the light"""
    for row, (start, end) in ((TALL - 2, (left - 1, right + 3)), (TALL - 1, (left + 1, right + 6))):
        for x in range(max(0, start), min(WIDE, end + 1)):
            if values[row, x, 3] == 0:
                values[row, x] = SHADOW


MIDDLE, LIP = 23, FOOT - len(BELLY) - 2


def whole():
    values = np.zeros((TALL, WIDE, 4))
    # the load, its back row first, and the dark of the mouth between its bricks
    values[LIP - 2:LIP, MIDDLE - 12:MIDDLE + 13] = (*MOUTH[0], 255)
    brick(values, 17, LIP - 7, 9, 3)
    leaning(values, 26, LIP - 4, 9, 2)

    brick(values, 12, LIP - 3, 9, 3)
    brick(values, 22, LIP - 3, 8, 2)
    wall(values, MIDDLE, LIP + 3)
    rim(values, MIDDLE, LIP, 15)
    outlined(values)
    grounded(values, 13, 33)

    return values


# the first row that is left of the wall in each column from its left edge on, torn down to the right
TEAR = [0, 0, 0, 0, 1, 0, 2, 1, 3, 5, 4, 6, 8, 7, 9, 8, 10, 11, 10, 12, 11, 12, 13, 12, 13, 14, 13, 14, 15, 14, 15]


def broken():
    standing = np.zeros((TALL, WIDE, 4))
    left = MIDDLE - 15 - 5
    wall(standing, MIDDLE - 5, LIP + 3)
    rim(standing, MIDDLE - 5, LIP, 15)
    values = np.zeros((TALL, WIDE, 4))
    # its far wall, in the dark, seen over the tear, a brick still in it
    for i, torn in enumerate(TEAR):
        for y in range(LIP + max(3, torn - 5), LIP + torn):
            if standing[y, left + i, 3]:
                values[y, left + i] = (*MOUTH[(i + y) % 2 if i % 3 else 1], 255)

        rows = slice(LIP + torn, TALL)
        values[rows, left + i] = standing[rows, left + i]

    # stakes that stand out of the tear, bent the way it burst
    for i, tall in ((8, 4), (12, 5), (16, 4), (20, 3)):
        for up in range(tall):
            put(values, left + i + up // 2, LIP + TEAR[i] - up, STRAW[3 if up < tall - 1 else 5])

    brick(values, 35, FOOT - 3, 9, 2.4)
    leaning(values, 26, FOOT - 2, 8, 3)
    brick(values, 37, FOOT - 8, 7, 2.8)
    for x, y, tone in ((44, 32, 3), (45, 32, 4), (46, 31, 4), (32, 25, 4), (33, 24, 5)):
        put(values, x, y, STRAW[tone])

    outlined(values)
    grounded(values, 8, 41)

    return values


def frames():
    return [Image.fromarray(np.clip(eased(one, INK), 0, 255).round().astype(np.uint8), 'RGBA') for one in (whole(), broken())]


if __name__ == '__main__':
    from sp_art import GAME

    FILE = GAME / 'sprites/lake/sambor-prei-kuk-breakables.png'
    SHEET = Image.open(FILE).convert('RGBA')
    for INDEX, PICTURE in enumerate(frames()):
        SHEET.paste(PICTURE, ((4 + INDEX) * WIDE, 0))
    SHEET.save(FILE, optimize=True)
