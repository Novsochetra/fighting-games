"""The hollow under the Ravine's road out, lit by the day alone: the crack in its roof (`dress/ra-day-crack.png`), what
comes down through it on the wall, whose stones break its edge (`dress/ra-hollow-day.png`, laid `'behind'`), the dust
that hangs in it (`dress/ra-day-dust-0..11.png`), the rock that fell when the roof broke
(`dress/ra-day-heap.png`) and the seedling that has come up behind it (`dress/ra-day-sprout.png`).
"""
import numpy as np
from PIL import Image

from sp_dress_kit import grounded
from sp_layers_west_kit import image, toned
from sp_zone_ravine_lamps import COOL, relief, stepped
from sp_zone_ravine_stones import ART, heap

WIDE, TALL = 92, 78
DAY = np.array([255, 218, 146], float)
# the shaft's middle at its top and how far it goes right for each row down, half its width there and at its foot
FROM, SLOPE, HALF = 46, 0.24, (4, 9)
# how much of the day each part of the shaft has, from its middle out
LIT = ((0.5, 0.52), (1, 0.38), (1.4, 0.18))
# and how little a stone that stands out breaks its edge
BROKEN = 0.4
# the crack row by row: how far in it starts, how wide its shaded side is, the sky seen through it, its side in the sun
CRACK = [
    (6, 0, 1, 0), (6, 1, 1, 0), (7, 1, 1, 0), (7, 1, 1, 1), (8, 1, 1, 1), (8, 1, 2, 1), (8, 1, 2, 1), (7, 1, 2, 1), (7, 1, 2, 2), (6, 1, 2, 2),
    (6, 1, 2, 2), (6, 2, 2, 2), (7, 2, 2, 2), (7, 2, 2, 2), (8, 2, 2, 2), (8, 2, 1, 3), (8, 2, 1, 3), (7, 2, 1, 4), (7, 3, 1, 4), (6, 3, 1, 4),
    (6, 3, 0, 5), (6, 3, 0, 5), (6, 3, 0, 6), (5, 4, 0, 6), (5, 4, 0, 6), (5, 3, 0, 7), (4, 4, 0, 7),
]
EDGE, SHADED, SKY, SUNLIT, LOW = (26, 38, 50), (74, 78, 82), (255, 246, 214), (244, 206, 142), (206, 144, 90)
MOTES, BEATS = 15, 12
MOTE, FAINT = (255, 244, 206), (212, 190, 150)
FALLEN = ([('chip', 25, 23, True), ('nub', 0, 23, False), ('chip', 11, 26, False)], 22)


def middle_at(row):
    return FROM + SLOPE * row


def half_at(row):
    return HALF[0] + (HALF[1] - HALF[0]) * row / TALL


def hollow():
    """how far each stone stands out moves the light's edge on it, as a lamp's in the other hollows"""
    rows, columns = np.indices((TALL, WIDE)).astype(float)
    rough = relief(WIDE, TALL, 9)
    away = np.abs(columns - middle_at(rows)) / half_at(rows) * (1 + BROKEN * rough)
    far = np.abs(columns - middle_at(rows)) * (1 + rough)

    values = np.zeros((TALL, WIDE, 4), float)
    values[..., :3] = COOL
    values[..., 3] = 255 * np.clip(stepped((far - 10) / 34, 6) * 0.62, 0.1, 0.62)
    for reach, share in reversed(LIT):
        here = away < reach
        values[here] = (*DAY, 255 * share)

    return image(values)


def crack():
    values = np.zeros((len(CRACK), 20, 4), float)
    for y, (start, shaded, sky, lit) in enumerate(CRACK):
        # its side in the sun is three stones deep, each a little lower in the light than the one over it
        bright = max(0, lit - (y - 8) // 7 - (y % 7 == 0))
        side = [SUNLIT] * bright + [LOW] * (lit - bright)
        for i, tone in enumerate((EDGE, *[SHADED] * shaded, *[SKY] * sky, *(EDGE if y % 7 == 1 and lit > 3 else one for one in side), EDGE)):
            values[y, start - 1 + i] = (*tone, 255)

    # its mouth is broken off stone by stone
    for up, first in enumerate((12, 10, 8)):
        values[len(CRACK) - 1 - up, first:] = 0

    return image(values)


def sprout():
    """the fig's own seedling, come up where the day reaches, its leaves full of it"""
    whole = Image.open(ART / 'dress/fi-seedling.png').convert('RGBA')

    return toned(whole.crop((0, 0, whole.width, whole.height - 2)), 1.5, 1.05, (255, 244, 206))


def dust(beat):
    """each mote sinks its own way down the shaft and is back at the top as the last beat ends"""
    chance = np.random.default_rng(12)
    values = np.zeros((TALL, WIDE, 4), float)
    for _ in range(MOTES):
        first, across, turns = chance.random(), chance.uniform(-0.8, 0.8), chance.random()
        down = (first + beat / BEATS) % 1
        y = 8 + down * (TALL - 14)
        x = middle_at(y) + half_at(y) * across + 1.6 * np.sin(2 * np.pi * (down * 2 + turns))
        shown = 0.08 < down < 0.94
        if shown:
            near = abs(x - middle_at(y)) < half_at(y) * 0.6 and int(beat + first * 9) % 4
            values[round(y), round(x)] = (*(MOTE if near else FAINT), 255)

    return image(values)


def build():
    return {
        'ra-hollow-day': hollow(), 'ra-day-crack': crack(), 'ra-day-heap': grounded(heap(*FALLEN), 'ra', 'ra-day-heap'),
        'ra-day-sprout': sprout(),
        **{f'ra-day-dust-{i}': dust(i) for i in range(BEATS)},
    }
