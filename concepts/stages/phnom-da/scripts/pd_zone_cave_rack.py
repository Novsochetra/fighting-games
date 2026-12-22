"""The raiders' oil store by the lake: a low rack of smoked bamboo with three jars that came from three houses, a tall
one with a neck, one that leans with a cloth tied over it, and a grey one with a cord round its shoulder. Lit cool on their left
by the hole's day and warm on their right by the hoist's lantern. Two more frames at the end of the mission's
breakables, whole and broken; run it again after `pd_zone_canal_breakables.py`, which writes the ones before them.

    ~/flux3-env/bin/python pd_zone_cave_rack.py
"""
import numpy as np
from PIL import Image, ImageDraw

from pd_art import GAME
from pd_hill_kit import picture_of
from pd_kit_matter import ramp
from pd_zone_cave_jars import BROWN, CORDED, FRAME, GREY, LEANING, NECKED, OCHRE, TALL, cloth, corded, jar

SHEET = GAME / 'sprites/lake/pd-breakables.png'
FIRST = 14
FOOT = 28
OUTLINE = (22, 16, 16)
CANE = ramp('#241914', '#3b2a1e', '#58402b', '#79593a', '#a07c50')


def cane(pixels, start, end, thick=2):
    """A stick of bamboo, lit along its upper or left edge, a knot every few pixels."""
    (x0, y0), (x1, y1) = start, end
    steps = max(abs(x1 - x0), abs(y1 - y0))
    level = abs(x1 - x0) > abs(y1 - y0)
    for i in range(steps + 1):
        x, y = round(x0 + (x1 - x0) * i / steps), round(y0 + (y1 - y0) * i / steps)
        for over in range(thick):
            tone = 3 - over * 2 + (i % 9 == 4) - 2 * (i % 9 == 5)
            pixels[(y + over, x) if level else (y, x + over)] = (*CANE[int(np.clip(tone, 0, 4))], 255)

    return pixels


def outlined(pixels):
    solid = pixels[..., 3] > 0
    near = np.zeros_like(solid)
    near[1:] |= solid[:-1]
    near[:-1] |= solid[1:]
    near[:, 1:] |= solid[:, :-1]
    near[:, :-1] |= solid[:, 1:]
    pixels[near & ~solid] = (*OUTLINE, 255)

    return pixels


def stood(pixels, feet):
    """On its ground: two rows of shade under each foot, wider than it."""
    for x in feet:
        for row, reach, dark in ((FOOT, 4, 150), (FOOT + 1, 5, 90)):
            for column in range(max(x - reach + 1, 0), min(x + reach + 1, FRAME)):
                if pixels[row, column, 3] == 0:
                    pixels[row, column] = (12, 11, 14, dark)

    return pixels


def whole():
    pixels = np.zeros((TALL, FRAME, 4))
    cane(pixels, (3, 12), (44, 11))
    for i, look in enumerate((CORDED, LEANING, NECKED)):
        jar(pixels, look, 661 + i)
    corded(pixels, CORDED)
    cloth(pixels, LEANING)
    cane(pixels, (1, 24), (46, 24))
    cane(pixels, (3, 9), (3, 28))
    cane(pixels, (43, 8), (43, 28))

    return picture_of(stood(outlined(pixels), (4, 44)))


# the heap: each shard's corners, and its clay; the first of a pair is its hollow side, in shade
SHARDS = [([(6, 28), (8, 21), (12, 20), (16, 28)], BROWN, -1), ([(9, 28), (13, 23), (19, 26), (18, 28)], BROWN, 1),
          ([(18, 28), (19, 20), (25, 19), (30, 28)], OCHRE, 0), ([(23, 28), (27, 23), (32, 28)], OCHRE, 1),
          ([(31, 28), (34, 21), (38, 23), (39, 28)], GREY, 0), ([(37, 28), (40, 25), (44, 28)], GREY, 1)]


def shard(pixels, corners, clay, light):
    """One piece of a jar, its broken edge pale, its left the side the day finds."""
    outline = Image.new('L', (FRAME, TALL))
    ImageDraw.Draw(outline).polygon(corners, fill=255)
    inside = np.asarray(outline) > 0
    first = np.argmax(inside, 0)
    for y, x in zip(*np.nonzero(inside)):
        across = (x - corners[0][0]) / (corners[-1][0] - corners[0][0])
        tone = 2.2 + light * 0.7 - across * 1.6 + 1.3 * (y == first[x])
        pixels[y, x] = (*clay[int(np.clip(round(tone), 0, 4))], 255)

    return pixels


def broken():
    pixels = np.zeros((TALL, FRAME, 4))
    cane(pixels, (3, 14), (3, 28))
    cane(pixels, (2, 25), (30, 19))
    for corners, clay, light in SHARDS:
        shard(pixels, corners, clay, light)
    cane(pixels, (24, 27), (45, 21))

    return picture_of(stood(outlined(pixels), (4, 24, 42)))


if __name__ == '__main__':
    sheet = Image.open(SHEET).convert('RGBA')
    out = Image.new('RGBA', (max(sheet.width, (FIRST + 2) * FRAME), TALL))
    out.paste(sheet, (0, 0))
    for i, picture in enumerate((whole(), broken())):
        out.paste(picture, ((FIRST + i) * FRAME, 0))
    out.save(SHEET, optimize=True)
    print(SHEET.name, out.size)
