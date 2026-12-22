"""The raiders' own stage over the flying palace wall, so that nobody stands on what is holy:

    decks/sp-moat-stage-160.png   three long boards laid end over end on bamboos, 48 over the gate platform and as
                                  long as it (160). Its bamboos stand before the wall's plain pilasters and past
                                  its two ends, never before a palace, and it clears the wall's coping by two rows

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_moat_stage.py
"""
import numpy as np
from PIL import Image

from sp_zone_moat_lib import GAME, rgb, stored

WIDE, TALL, WALK = 164, 51, 1
# from where the sun strikes to the shade, then the outline
CANE = ['#f0d8a0', '#d8b478', '#b08a56', '#7c6448', '#4c4a48']
BOARD = ['#e8c890', '#c89c62', '#9c7448', '#6c5240']
# the middle one has lain in the rain longer
GREYED = ['#d6c49c', '#aa9470', '#80705a', '#5a5048']
ROPE = ['#ead0a0', '#a88058', '#5c4a42']
EDGE = '#1f2c35'
# each bamboo's left column: past the wall's left end, before its second and fourth pilasters, past its broken end
POLES = [(1, 0), (41, 1), (118, 1), (157, 0)]
THICK = 5
# where each board begins and ends, and how far it lies over the next
BOARDS = [(0, 58), (56, 111), (109, 164)]


def put(values, x, y, tone):
    if 0 <= y < values.shape[0] and 0 <= x < values.shape[1]:
        values[y, x] = (*rgb(tone), 255)


def bamboo(values, left, dim, chance):
    """lit down its left side, a pale ring and a dark one at every joint, its foot in the grass"""
    joint = int(chance.integers(12, 17))
    for y in range(4, TALL):
        ring = y == joint
        under = y == joint + 1
        for x in range(THICK):
            step = [0, 1, 1, 2, 3][x] + dim + (-1 if ring else 2 if under else 0)
            put(values, left + x, y, CANE[int(np.clip(step, 0, 4))])

        put(values, left + THICK, y, EDGE)
        if ring:
            put(values, left - 1, y, CANE[2])

        if under:
            joint += int(chance.integers(10, 14))


def boards(values, chance):
    """seen from their long edge: a pale worn top, grain in runs, a dark foot, a nail or two at each end"""
    for i, (start, end) in enumerate(BOARDS):
        wood = GREYED if i == 1 else BOARD
        for x in range(start, end):
            put(values, x, WALK, wood[0 if chance.random() > 0.12 else 1])
            put(values, x, WALK + 1, wood[1])
            put(values, x, WALK + 2, wood[1 if (x // 7 + i) % 3 else 2])
            put(values, x, WALK + 3, wood[2])
            put(values, x, WALK + 4, EDGE)

        for _ in range(4):
            x, long = int(chance.integers(start + 3, end - 12)), int(chance.integers(4, 9))
            for column in range(x, x + long):
                put(values, column, WALK + 2, wood[2])

        for x in (start + 4, end - 5):
            put(values, x, WALK + 2, wood[3])

        for down in range(4):
            put(values, end - 1, WALK + down, wood[3])
            put(values, start, WALK + down, wood[0] if down < 2 else wood[1])

    # splinters broken from the lower edge, so its line is not a ruler's
    for x in (22, 23, 71, 97, 98, 131):
        put(values, x, WALK + 3, EDGE)
        values[WALK + 4, x] = 0


def lashing(values, left):
    """rope wound over board and bamboo, its ends left hanging"""
    for y in range(WALK + 1, WALK + 9):
        for x in range(-1, THICK + 1):
            tone = ROPE[2] if (x + y) % 3 == 0 else ROPE[0] if x < 2 else ROPE[1]
            put(values, left + x, y, tone)

    for down, dx in ((9, 1), (10, 1), (11, 0), (12, 0), (9, 4), (10, 5), (11, 5)):
        put(values, left + dx, WALK + down, ROPE[1])


def stage():
    values, chance = np.zeros((TALL, WIDE, 4), np.uint8), np.random.default_rng(22)
    for left, dim in POLES:
        bamboo(values, left, dim, chance)

    boards(values, chance)
    for left, _ in POLES:
        lashing(values, left)

    return Image.fromarray(values, 'RGBA')


if __name__ == '__main__':
    stored(stage(), GAME / 'decks/sp-moat-stage-160.png')
