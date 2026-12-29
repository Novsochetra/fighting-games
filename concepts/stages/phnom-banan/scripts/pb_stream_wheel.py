"""The turning water wheel, after the painting `waterwheel` and in its colours: bamboo rim, twelve
spokes, twenty-four tubes that fill at the foot, ride up on the left and pour into the trough as they
go over the top. Drawn anew for each of its twelve pictures, so its light stays where the sun is; after
twelve each spoke stands where the next one stood.

    ~/flux3-env/bin/python pb_stream_wheel.py [trial folder]
"""
import sys

import numpy as np
from PIL import Image

from pb_art import save
from pb_fit import shrunk

FRAMES = 12
SPOKES = 12
TUBES = 24
FINE = 3
CELL = (176, 122)
HUB = (62, 56)
RIM = 45
WATER = 106
LIGHT = np.array([-0.62, -0.78])

LINE = (20, 36, 42)
CREAM = (246, 220, 156)
GOLD = (200, 154, 68)
OLIVE = (146, 122, 62)
MOSS = (92, 104, 78)
DEEP = (50, 70, 70)
FOAM = (226, 236, 222)
PALE = (166, 204, 200)
STREAM = (96, 154, 160)
BED = (52, 98, 108)
BAMBOO = (CREAM, GOLD, OLIVE, MOSS, DEEP)
FAR = (OLIVE, MOSS, MOSS, DEEP, DEEP)

ys, xs = (np.mgrid[0:CELL[1] * FINE, 0:CELL[0] * FINE] + 0.5) / FINE


def paint(canvas, mask, colour):
    canvas[mask] = (*colour, 255)


def pole(canvas, start, end, width, tones=BAMBOO, joints=0, shift=0.0):
    """A round bamboo from one end to the other: light on the side that faces the sun, a dark line
    round it, and a joint every so many pixels."""
    start, end = np.array(start, float), np.array(end, float)
    length = np.hypot(*(end - start))
    way = (end - start) / length
    side = np.array([-way[1], way[0]])
    if side @ LIGHT < 0:
        side = -side

    along = (xs - start[0]) * way[0] + (ys - start[1]) * way[1]
    across = (xs - start[0]) * side[0] + (ys - start[1]) * side[1]
    half = width / 2
    inside = (along >= 0) & (along <= length)
    paint(canvas, (along > -0.8) & (along < length + 0.8) & (np.abs(across) <= half + 0.8), LINE)
    paint(canvas, inside & (np.abs(across) <= half), tones[2])
    paint(canvas, inside & (across > -half * 0.2) & (across <= half), tones[1])
    paint(canvas, inside & (across > half * 0.36) & (across <= half), tones[0])
    paint(canvas, inside & (across >= -half) & (across < -half * 0.55), tones[3])
    if joints:
        joint = np.mod(along + shift, joints) < 1
        paint(canvas, inside & joint & (np.abs(across) <= half), tones[4])


def ring(canvas, centre, radii, tones, turn=0.0):
    low, high = radii
    dx, dy = xs - centre[0], ys - centre[1]
    away = np.hypot(dx, dy)
    band = (away >= low) & (away <= high)
    facing = (dx * LIGHT[0] + dy * LIGHT[1]) / np.maximum(away, 0.01)
    paint(canvas, (away >= low - 0.8) & (away <= high + 0.8), LINE)
    for least, tone in ((-2, 3), (-0.62, 2), (0.12, 1)):
        paint(canvas, band & (facing > least), tones[tone])

    # the sun catches the outer edge above and the inner edge below, as it goes round the bamboo
    paint(canvas, band & (away > high - 1.1) & (facing > 0.3), tones[0])
    paint(canvas, band & (away < low + 1.1) & (facing < -0.5), tones[2])
    paint(canvas, band & (away > high - 1.1) & (facing < -0.4), tones[4])
    angle = np.mod(np.arctan2(dy, dx) - turn, 2 * np.pi / SPOKES)
    paint(canvas, band & (np.abs(angle - np.pi / SPOKES) * away < 0.7), tones[4])


def round_piece(canvas, centre, radius, tones):
    dx, dy = xs - centre[0], ys - centre[1]
    away = np.hypot(dx, dy)
    lit = np.hypot(dx - LIGHT[0] * radius * 0.4, dy - LIGHT[1] * radius * 0.4)
    paint(canvas, away <= radius + 0.8, LINE)
    paint(canvas, away <= radius, tones[2])
    paint(canvas, (away <= radius) & (lit < radius * 0.95), tones[1])
    paint(canvas, (away <= radius) & (lit < radius * 0.42), tones[0])


def spot_at(angle, radius, centre=HUB):
    return centre[0] + np.cos(angle) * radius, centre[1] + np.sin(angle) * radius


def tube_at(angle):
    """A tube lashed over the rim, its mouth ahead and a little out, so it holds till it is past the top."""
    middle = np.array(spot_at(angle, RIM + 2))
    lean = angle + np.pi / 2 - np.radians(28)
    way = np.array([np.cos(lean), np.sin(lean)])

    return middle - way * 6, middle + way * 6.5


def wheel(canvas, turn):
    behind = (HUB[0] + 5, HUB[1] - 1)
    ring(canvas, behind, (RIM - 3, RIM), FAR, turn)
    for i in range(SPOKES):
        angle = turn + i * 2 * np.pi / SPOKES
        pole(canvas, spot_at(angle, 6, behind), spot_at(angle, RIM - 2, behind), 1.8, FAR)

    for i in range(TUBES):
        angle = turn + (i + 0.5) * 2 * np.pi / TUBES
        pole(canvas, spot_at(angle, RIM - 3), spot_at(angle, RIM + 5, behind), 2.2, FAR)

    ring(canvas, HUB, (RIM - 5, RIM), BAMBOO, turn)
    for i in range(SPOKES):
        angle = turn + i * 2 * np.pi / SPOKES
        pole(canvas, spot_at(angle, 7), spot_at(angle, RIM + 1), 2.4, joints=11, shift=i * 3)

    for i in range(TUBES):
        foot, mouth = tube_at(turn + (i + 0.5) * 2 * np.pi / TUBES)
        pole(canvas, foot, mouth, 3.6, joints=6, shift=2)
        paint(canvas, np.hypot(xs - mouth[0], ys - mouth[1]) < 1.7, DEEP)

    round_piece(canvas, HUB, 7.5, BAMBOO)
    round_piece(canvas, HUB, 2.2, FAR)


TROUGH = (66, 164, 27)


def frame_behind(canvas):
    pole(canvas, (HUB[0] + 6, HUB[1] - 5), (HUB[0] - 14, 116), 3, FAR, joints=14)
    pole(canvas, (HUB[0] + 6, HUB[1] - 5), (HUB[0] + 30, 116), 3, FAR, joints=14)
    for x in (124, 154):
        pole(canvas, (x + 7, TROUGH[2] + 3), (x + 12, 116), 2.6, FAR, joints=13)


def frame_before(canvas):
    pole(canvas, (HUB[0], HUB[1] - 4), (HUB[0] - 22, 117), 4, joints=15, shift=4)
    pole(canvas, (HUB[0], HUB[1] - 4), (HUB[0] + 22, 117), 4, joints=15, shift=9)
    round_piece(canvas, HUB, 3.4, BAMBOO)
    for x in (120, 150):
        pole(canvas, (x, TROUGH[2] + 4), (x - 4, 117), 3.4, joints=14, shift=x % 9)
        pole(canvas, (x - 1, TROUGH[2] + 16), (x + 11, TROUGH[2] + 5), 2.4, joints=0)

    left, right, top = TROUGH
    pole(canvas, (left, top + 2.4), (right, top + 2.4), 5.4, joints=17, shift=5)
    # sawn open along its top, so the water in it is seen
    paint(canvas, (xs > left + 2) & (xs < right) & (ys > top - 1.4) & (ys < top + 0.6), LINE)
    paint(canvas, (xs > left + 2) & (xs < right) & (ys > top - 0.6) & (ys < top + 0.6), STREAM)


def small(canvas):
    return np.asarray(shrunk(Image.fromarray(canvas), width=CELL[0])).copy()


def dot(picture, x, y, colour, alpha=255):
    x, y = int(round(x)), int(round(y))
    if 0 <= x < CELL[0] and 0 <= y < CELL[1]:
        picture[y, x] = (*colour, alpha)


def pour(picture, turn, frame):
    """What each tube lets go as it tips past the top, down into the trough."""
    for i in range(TUBES):
        angle = turn + (i + 0.5) * 2 * np.pi / TUBES
        past = np.degrees(np.mod(angle + np.pi / 2 + np.pi, 2 * np.pi) - np.pi)
        if not 6 < past < 62:
            continue

        _, mouth = tube_at(angle)
        full = 1 - abs(past - 30) / 34
        for step in range(max(0, int(TROUGH[2] - mouth[1]))):
            shade = (step + i * 3 - frame * 2) % 5
            x = mouth[0] + 1 + min(3, step * 0.35)
            dot(picture, x, mouth[1] + step, FOAM if shade < 2 else PALE)
            dot(picture, x + 1, mouth[1] + step, PALE if shade < 3 else STREAM)
            if full > 0.4:
                dot(picture, x - 1, mouth[1] + step, STREAM if shade < 3 else PALE)

        dot(picture, mouth[0] + 1 + frame % 3, TROUGH[2] - 2, FOAM)
        dot(picture, mouth[0] - 1 - frame % 2, TROUGH[2] - 1, FOAM)
        dot(picture, mouth[0] + 6 - frame % 2, TROUGH[2] - 1, FOAM)


def trough_water(picture, frame):
    left, right, top = TROUGH
    for x in range(left + 3, right):
        if (x - frame * 2) % 24 in (0, 1, 2, 9, 15, 16):
            dot(picture, x, top - 0.4, FOAM if (x - frame * 2) % 24 < 3 else PALE)

    # off its end in one thread that breaks into beads as it falls
    for step in range(WATER - top + 2):
        x = right + 1 + min(5, step ** 0.5 * 0.9)
        beat = (step - frame * 4) % 16
        torn = step > 44 and beat in (12, 13, 14, 15)
        if not torn:
            dot(picture, x, top + step, FOAM if beat < 5 else PALE)
            dot(picture, x + 1, top + step, PALE if beat < 8 else STREAM)
        if step > 26 and beat in (3, 10):
            dot(picture, x - 1 + 3 * (step % 2), top + step, PALE)


def drips(picture, frame):
    for i in range(11):
        age = ((frame + i * 5) % FRAMES) / FRAMES
        x = 14 + (i * 23) % 92
        start = HUB[1] + np.sqrt(max(0, RIM ** 2 - (x - HUB[0]) ** 2)) * (0.55 + (i % 3) * 0.15)
        y = start + age ** 1.6 * 46
        if y < WATER:
            dot(picture, x, y, FOAM if i % 2 else PALE)
            if age > 0.4:
                dot(picture, x, y - 1, PALE)


def foot(picture, frame):
    """Under the line the wheel is seen through the water, and the line froths where it dips and rises."""
    below = picture[WATER:]
    solid = below[..., 3] > 0
    below[solid, :3] = (below[solid][:, :3] * 0.3 + np.array(BED) * 0.7).astype(np.uint8)
    fade = np.arange(below.shape[0])[:, None] + (np.arange(CELL[0])[None] % 2) * 2 > 9
    below[fade & solid] = 0

    turn = frame / FRAMES * 2 * np.pi
    for x in range(24, 104):
        wave = np.sin(x * 0.42 + turn) + np.sin(x * 0.19 - turn * 2)
        if wave > -0.4:
            dot(picture, x, WATER, FOAM if wave > 0.7 else PALE)
        if wave > 1.1:
            dot(picture, x, WATER - 1, FOAM)
        if (x + frame) % 12 < 5 and 28 < x < 98:
            dot(picture, x - 6, WATER + 3 + (x // 12) % 3, PALE, 190)

    for side, spread in ((36, -1), (88, 1)):
        for i in range(5):
            age = ((frame + i * 5) % FRAMES) / FRAMES
            dot(picture, side + spread * (2 + age * (4 + i * 2)), WATER - 1 - np.sin(age * np.pi) * (4 + i * 1.6), FOAM if i % 2 else PALE)

    for i in range(6):
        age = ((frame + i * 2) % FRAMES) / FRAMES
        away = (1 if i % 2 else -1) * age * (6 + i)
        dot(picture, TROUGH[1] + 6 + away, WATER - np.sin(age * np.pi) * (3 + i % 3), FOAM)
    for x in range(TROUGH[1] - 2, TROUGH[1] + 12):
        if (x + frame) % 4 < 3:
            dot(picture, x, WATER, FOAM if (x + frame) % 3 else PALE)


def picture_of(frame):
    turn = np.radians(frame * 360 / SPOKES / FRAMES)
    canvas = np.zeros((*xs.shape, 4), np.uint8)
    frame_behind(canvas)
    wheel(canvas, turn)
    frame_before(canvas)
    picture = small(canvas)
    foot(picture, frame)
    drips(picture, frame)
    pour(picture, turn, frame)
    trough_water(picture, frame)

    return Image.fromarray(picture)


if __name__ == '__main__':
    folder = sys.argv[1] if len(sys.argv) > 1 else 'fx'
    for number in range(FRAMES):
        out = save(picture_of(number), f'{folder}/water-wheel-{number}.png')
    print(out)
