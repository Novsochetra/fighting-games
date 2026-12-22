"""The wind that gets up over the Lion Terrace once the fight turns: rolls of the flags' own dust that run low across
them (`fx/te-gust-0..3.png`), and the krama at the hoist's head streaming out on it (`dress/te-cloth-4..7.png`). Every
pixel solid or clear, lit from the upper left, torn to rags behind.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_terrace_gust.py

It writes the dust; the krama goes out with the zone's other pieces (sp_zone_terrace.py).
"""
import math

import numpy as np
from PIL import Image

from sp_dress_kit import save
from sp_zone_terrace_props import cloth
from sp_zone_terrace_stone import Paint

SIZE, FLOOR = (112, 24), 22
DUST = [(240, 218, 176), (222, 194, 150), (200, 168, 128), (168, 142, 114), (128, 120, 108)]
SUN = (-0.5, -0.72, 0.48)
STEPS = (0.62, 0.3, -0.04, -0.4)
# the roll's puffs, its head at the right: (how far along, how high over the flags, half its width)
PUFFS = [
    (16, 2, 4), (30, 4, 4), (40, 2, 5), (50, 6, 5), (58, 3, 5), (66, 9, 5), (70, 4, 6), (78, 11, 5), (76, 6, 6),
    (85, 4, 5), (87, 9, 6), (93, 12, 3), (95, 5, 6), (101, 8, 3), (102, 3, 4), (107, 4, 2),
]
# what trails behind and over it: (its left end, its row over the flags, how long)
STREAKS = [(0, 2, 16), (8, 6, 14), (4, 10, 9), (24, 9, 15), (38, 13, 12), (56, 17, 13), (12, 0, 20), (46, 0, 24), (72, 19, 10)]
BEATS = 4
# it hugs the flags
LOW = 0.8


def roll(beat):
    """the dust at one beat of its turning: each puff swells and sinks in turn, so it tumbles as it runs"""
    paint = Paint(*SIZE)
    rng = np.random.default_rng(31 + beat)
    turn = beat / BEATS * 2 * math.pi
    for i, (along, up, size) in enumerate(PUFFS):
        half = size + 0.9 * math.sin(turn + i * 1.9)
        puff(paint, (along + math.cos(turn + i), FLOOR - up * LOW - 0.8 * math.sin(turn + i * 1.3)), half * 0.9, along / SIZE[0], rng)

    for i, (left, up, long) in enumerate(STREAKS):
        start = left + round(3 * math.sin(turn + i * 2.1))
        for x in range(start, start + long):
            if (x + i) % 9 != 8:
                paint.put(x, FLOOR - round(up * LOW), DUST[1 if x > start + long * 0.6 else 2])

    return paint.values


def puff(paint, middle, half, ahead, rng):
    """one puff, round at the roll's head and drawn out flat along its rows toward its tail"""
    across, up = half * (1.9 - 0.9 * ahead), half * (0.4 + 0.6 * ahead)
    for y in range(int(middle[1] - up), min(FLOOR, int(middle[1] + up)) + 1):
        slip = round((1 - ahead) * int(rng.integers(-3, 4)))
        for x in range(int(middle[0] - across), int(middle[0] + across) + 1):
            u, v = (x + 0.5 - middle[0]) / across, (y + 0.5 - middle[1]) / up
            near = u * u + v * v
            if near > 1:
                continue

            light = u * SUN[0] + v * SUN[1] + math.sqrt(1 - near) * SUN[2] - 0.12
            paint.put(x + slip, y, DUST[sum(light < step for step in STEPS)])


CLOTH = [(238, 206, 160), (214, 112, 72), (176, 78, 58), (120, 56, 52)]
KNOT = (96, 64, 52)
LONG = 19
# wide enough to stream out in, its knot in the middle as it hangs
CLOTH_SIZE, HANGS = (34, 14), 10


def streaming(beat):
    """the krama blown out straight from its knot, a wave running down it to its loose end"""
    paint = Paint(*CLOTH_SIZE)
    for along in range(LONG):
        wave = math.sin(along / 2.7 - beat * math.pi / 2) * 1.9 * (along / LONG)
        top = 2 + round(along * 0.2 + wave)
        rising = math.cos(along / 2.7 - beat * math.pi / 2) < 0
        for row in range(4):
            check = (along // 2 + row) % 2 and row in (0, 2)
            tone = CLOTH[3] if row == 3 else CLOTH[0] if check and rising else CLOTH[1 if rising or row == 0 else 2]
            if along < LONG - 1 or row % 2 == 0:
                paint.put(HANGS + 4 + along, top + row, tone)

    for column in range(HANGS + 2, HANGS + 7):
        paint.put(column, 0, KNOT)
        paint.put(column, 1, CLOTH[2])

    return paint.values


def krama(frame):
    """hanging in the noon wind, then (the later half) blown out by the gusts"""
    if frame >= BEATS:
        return streaming(frame - BEATS)

    hanging, sheet = cloth(frame), Paint(*CLOTH_SIZE)
    sheet.values[:, HANGS:HANGS + hanging.shape[1]] = hanging

    return sheet.values


if __name__ == '__main__':
    for beat in range(BEATS):
        save(Image.fromarray(roll(beat), 'RGBA'), f'te-gust-{beat}', 'fx')
