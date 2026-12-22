"""What goes round the things that fall: the raiders' shores, spilled brick and dry creepers."""
import random

import numpy as np
from PIL import Image

from sp_topples_shape import GROWTH, outlined, picture

BRICK_TONES = ((232, 138, 72), (188, 84, 34), (104, 42, 30))
CREEPERS = [(*tone, 255) for tone in (GROWTH[2], GROWTH[1], GROWTH[3])]


# the shore is the same weathered timber as the pole the game draws from its sill, rope and all
TIMBER = [(38, 22, 26), (94, 72, 54), (140, 110, 74), (200, 162, 108)]


def timber(array, x, y, long, ends=(0, 0)):
    """a squared timber lying level, its top lit; `ends` splinter it by so many columns"""
    for column in range(long):
        gone = [ends[0] - column if column < ends[0] else 0, ends[1] - (long - 1 - column) if long - 1 - column < ends[1] else 0]
        torn = max(gone)
        rows = [r for r in range(6) if (r * 5 + column // 2) % 7 >= torn]
        for row in rows:
            tone = 0 if row in (0, 5) else 3 if row == 1 else 1 if row == 4 or (row == 3 and column % 13 < 5) else 2
            array[y + row, x + column] = (*TIMBER[tone], 255)

    for column, gone in ((0, ends[0]), (long - 1, ends[1])):
        if not gone:
            array[y:y + 6, x + column] = (*TIMBER[0], 255)


def lashing(array, x, y):
    for i, tone in enumerate((3, 0, 3)):
        array[y - 1:y + 7, x + i * 2] = (*TIMBER[tone], 255)


def block(array, x, y, wide, tall, slope=0):
    """a wedge or a stake, lit on its top and left"""
    for column in range(wide):
        high = tall - (column * tall // wide if slope else 0)
        for row in range(high):
            edge = row == 0 or column in (0, wide - 1)
            array[y - high + row + 1, x + column] = (*TIMBER[0 if edge else 3 if row == 1 else 2], 255)


def shore_strip():
    """the sill with its wedge driven, the wedge knocked out of it, and the timber down across it. Its foot
    is on the pixel (28, 60) of each 72 x 64"""
    driven, loose, down = (np.zeros((64, 72, 4), np.uint8) for _ in range(3))
    for array in (driven, loose):
        timber(array, 14, 55, 30)
        block(array, 15, 57, 4, 9)

    block(driven, 30, 55, 11, 7, slope=1)
    block(loose, 45, 60, 11, 6, slope=1)

    timber(down, 2, 55, 36, ends=(0, 6))
    timber(down, 41, 55, 27, ends=(7, 0))
    lashing(down, 58, 55)

    return [picture(frame) for frame in (driven, loose, down)]


def brick(array, x, y, wide, high, tones):
    light, body, dark = tones
    array[y - high:y, x:x + wide] = (*body, 255)
    array[y - high, x:x + wide] = (*light, 255)
    array[y - 1, x:x + wide] = (*dark, 255)


def spilled(width, seed, rows=(0.8, 0.4, 0.15), slope=1.0, tones=BRICK_TONES):
    """loose bricks lying where the wall burst, two or three deep, thinning out to the right by `slope`"""
    chance = random.Random(seed)
    out = np.zeros((len(rows) * 3 + 3, width, 4), np.uint8)
    floor = out.shape[0]
    for row, share in enumerate(rows):
        x = chance.randint(0, 4)
        while x < width - 7:
            wide = chance.choice([4, 5, 6])
            under = out[min(floor - 1, floor - row * 3), x + 1:x + wide - 1, 3]
            held = row == 0 or under.all()
            if held and chance.random() < share * (1 - slope * 0.8 * x / width):
                brick(out, x, floor - row * 3, wide, chance.choice([3, 3, 4]), tones)

            x += wide + chance.choice([0, 1, 1, 3])

    return outlined(picture(out)).crop((1, 0, width + 1, floor + 1))


def hung(array, x, y, length, seed):
    """a dry creeper down from an underside, a pixel wide, a leaf here and there"""
    chance = random.Random(seed)
    for step in range(length):
        if y + step >= array.shape[0]:
            return

        x += chance.choice([0, 0, 0, 1, -1]) if step % 3 == 2 else 0
        array[y + step, x] = CREEPERS[2] if step % 4 else CREEPERS[0]
        if step % 4 == 1 and step < length - 1:
            side = chance.choice([-1, 1])
            array[y + step, x + side] = CREEPERS[1]
            array[y + step + 1, x + side] = CREEPERS[0]
