"""A raiders' canoe hauled up on the Dry Forest's shore: a dugout on its keel seen from its side, its bow lifted on
a stone, adze marks along its flank, a paddle leant on it and its rope run out to a stake driven in by the water.

    dress/fo-canoe.png   its stake at its right end; feet on the last row but two

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_canoe.py
"""
import math

from sp_zone_forest_ink import GRASS, ROOT, TEAL, blade, canvas, chances, outlined, put, saved, shadow_under
from sp_zone_forest_stones import SANDSTONE, stone

WIDTH, HEIGHT, FOOT = 84, 30, 27
WOOD = ['d6b078', 'b08a5c', '8e6c4a', '6e543f', '4e463e', '3a464a']
PADDLE = ['dcc088', 'a88054', '6a5040']
# the hull: its first and last column; and the stake's column
BOW, STERN, STAKE = 3, 61, 76


def sheer(x):
    """the row of its rim: high at the bow, low amidships, up a little at the stern"""
    share = (x - BOW) / (STERN - BOW)

    return 9 + 6.4 * math.sin(math.pi * min(1, 0.16 + share * 0.86)) ** 0.8 - 3 * (1 - share) + 2.2 * share


def keel(x):
    share = (x - BOW) / (STERN - BOW)
    ends = max(0.0, 1 - min(share / 0.2, (1 - share) / 0.13))

    return FOOT - 3 * (1 - share) - 8 * ends ** 1.7


def hull(array, chance):
    for x in range(BOW, STERN + 1):
        top, foot = sheer(x), keel(x)
        for y in range(round(top), round(foot)):
            down = (y - top) / max(1.0, foot - top)
            tone = 0 if y == round(top) else 4 if y == round(top) + 1 else 1 if down < 0.42 else 2 if down < 0.66 else 3 if down < 0.86 else 5
            # adze marks, short and level, in rows that do not answer each other
            marked = (x + round(down * 5) * 7) % 13 < 5 and round(down * 9) % 3 == 1
            put(array, x, y, WOOD[min(5, tone + (marked and tone > 0) + (x > STERN - 7))])

    # a split plugged with resin, and the dark of its inside over the far rim
    for i in range(9):
        put(array, 22 + i, round(sheer(22)) + 5 + i // 4, WOOD[4])
        if i % 3 == 1:
            put(array, 22 + i, round(sheer(22)) + 6 + i // 4, WOOD[0])

    for x in range(BOW + 9, STERN - 7):
        put(array, x, round(sheer(x)) - 1, WOOD[3] if chance.random() < 0.8 else WOOD[2])


def paddle(array):
    """leant on the rim amidships, its blade up in the sun"""
    for i in range(21):
        x, y = 47 - round(i * 0.62), FOOT - 1 - i
        put(array, x, y, PADDLE[0] if i % 6 else PADDLE[1])
        put(array, x + 1, y, PADDLE[2])

    for dy, half in enumerate((1, 2, 2, 2, 2, 1)):
        for dx in range(-half, half + 1):
            put(array, 34 + dx - dy // 5, dy + 1, PADDLE[0 if dx < 0 else 1 if dx < 2 else 2])


def moored(array):
    """the stake, its rope hitched twice round it and slack along the ground to the stern"""
    for y in range(12, FOOT):
        for dx, tone in enumerate((ROOT[0], ROOT[2], ROOT[4])):
            put(array, STAKE + dx, y, tone)

    for dx, tone in enumerate((ROOT[0], ROOT[0], ROOT[1])):
        put(array, STAKE + dx, 11, tone)

    for y in (16, 18):
        for dx in range(-1, 4):
            put(array, STAKE + dx, y, GRASS[1] if dx < 2 else GRASS[3])

    for i in range(STAKE - STERN + 3):
        share = i / (STAKE - STERN + 2)
        x, y = STERN - 3 + i, round(17 + 2 * share + 7.4 * math.sin(math.pi * share) ** 0.8)
        put(array, x, y, GRASS[1] if i % 3 else GRASS[3])
        put(array, x, y + 1, GRASS[4])


def canoe():
    chance = chances(48)
    array = canvas(WIDTH, HEIGHT)
    stone(array, (5, FOOT - 6), (13, 6), chance, SANDSTONE)
    hull(array, chance)
    paddle(array)
    outlined(array, TEAL[4])
    moored(array)
    for x in (2, 19, 33, 52, 58, 74, 80):
        for dx in range(3):
            blade(array, x + dx, FOOT, chance.randint(2, 6), chance)

    shadow_under(array, 3)

    return array


if __name__ == '__main__':
    saved(canoe(), 'dress/fo-canoe.png')
