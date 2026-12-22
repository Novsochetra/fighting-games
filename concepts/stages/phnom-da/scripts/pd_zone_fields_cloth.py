"""Cloth in the wind: a krama on its pole, and the tarp the raiders hung over their fire."""
import numpy as np

from pd_dress_water_bamboo import bamboo_pole
from pd_dress_water_motion import shadowed
from pd_zone_fields_sluice import ROPE
from pd_zone_fields_tools import INK, blank, line, picture, ringed
from pd_zone_fields_warm import warmed

RED = ((206, 78, 60), (170, 50, 44), (114, 34, 36))
CREAM = ((232, 218, 188), (202, 184, 152), (148, 128, 108))
CANVAS = ((168, 170, 146), (140, 144, 124), (110, 116, 102), (82, 88, 80), (58, 64, 60))
PATCH = ((132, 122, 98), (114, 104, 84))
STITCH = (196, 190, 164)
# the fire's heart in the tarp's own picture
FIRE_UNDER = (72, 42)


def ringed_same(pixels):
    """An outline without growing the picture."""
    return ringed(pixels, INK, foot=False)[1:-1, 1:-1]


def cloth(beat, size=(27, 24)):
    """One frame of a krama that flies to the right from its pole: red and cream checks on a wave."""
    out = blank(size[0], size[1])
    for x in range(size[0] - 1):
        share = x / size[0]
        lift = np.sin(share * 5.4 - beat * np.pi / 2) * 4.2 * share ** 0.7 + share * 3
        slope = np.cos(share * 5.4 - beat * np.pi / 2)
        tall = 11 - round(share * 2)
        for y in range(tall):
            row = round(3 + lift + y)
            if not 0 <= row < size[1] or (x > size[0] - 5 and (x + y + beat) % 3 == 0):
                continue

            checks = CREAM if (x // 2 + y // 2) % 2 else RED
            tone = 0 if slope > 0.35 else 1 if slope > -0.45 else 2
            out[row, x] = (*checks[tone], 255)

    return ringed_same(out)


def krama_pole(beat, tall=74):
    pole = np.asarray(bamboo_pole(tall, start=8)).copy()
    pole[0, 1:5] = (*INK, 255)
    out = blank(35, tall)
    out[:, :6] = pole
    flag = cloth(beat)
    art = out[1:25, 5:32]
    np.copyto(art, flag, where=flag[..., 3:] > 0)
    for row in (4, 5, 12, 13):
        out[row, 0:6] = (*ROPE[row % 2], 255)

    return shadowed(picture(out))


def patched(out, left, top):
    """A piece of other cloth sewn on where the tarp tore: a rough oval, its stitches pale."""
    for y in range(7):
        half = round(5 * np.sqrt(max(0.0, 1 - ((y - 3) / 3.6) ** 2))) + (y % 3 == 1)
        for x in range(left - half, left + half + 1):
            edge = abs(x - left) >= half or y in (0, 6)
            colour = PATCH[0] if (y + x) % 5 else PATCH[1]
            out[top + y, x] = (*(STITCH if edge and (x + y) % 2 else colour), 255)

    return out


def tarp(beat):
    """The raiders' tarp over their fire: a sheet hung between two poles, sagging, its hem torn, a
    line from each pole to a peg. It lifts a little with the wind."""
    size = (112, 58)
    out = blank(*size)
    line(out, (15, 6), (1, 56), ROPE[1])
    line(out, (97, 9), (111, 56), ROPE[1])
    random = np.random.default_rng(3)
    torn = random.integers(0, 4, 90) + 2 * (np.sin(np.arange(90) * 0.41) > 0.86)
    for column in range(82):
        share = column / 81
        lift = np.sin(share * np.pi) * (1.6 * np.sin(beat * np.pi / 2 + share * 4))
        top = 6 + 3 * share + np.sin(share * np.pi) * 8 - lift
        for row in range(round(top), round(top) + 14 - torn[column]):
            down = (row - top) / 14
            fold = np.sin(column * 0.33 + down * 2) * 0.9 + np.sin(column * 0.13) * 0.7
            tone = int(np.clip(round(1.4 + down * 1.6 + fold), 0, 4))
            out[row, 15 + column] = (*CANVAS[tone], 255)
        stain = round(top) + 9 + round(1.5 * np.sin(column * 0.5))
        if 52 < column < 70 and stain < round(top) + 14 - torn[column]:
            out[stain:round(top) + 14 - torn[column], 15 + column] = (*CANVAS[min(4, 3 + column % 2)], 255)
    out = patched(out, 36, round(6 + 3 * 0.25 + 8) + 1)
    out = ringed_same(out)
    for x, top in ((14, 2), (96, 5)):
        pole = np.asarray(bamboo_pole(58 - top, start=9))
        out[top:, x - 1:x + 5] = np.where(pole[..., 3:] > 0, pole, out[top:, x - 1:x + 5])
        for row in (4, 5):
            out[top + row, x - 1:x + 5] = (*ROPE[row % 2], 255)

    # the fire burns by its right pole: the hem and the poles' near sides take its light, more and less
    return picture(warmed(out, FIRE_UNDER, 58 + (0, 4, -3, 2)[beat], 0.6, 0.95))
