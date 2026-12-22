"""The last of the rains under the Ravine's rope bridge (`dress/ra-wash-0..15.png`): a small pool let into the straw,
wet mud round it, the sky and the orange rock behind it given back in broken strokes, two glints that travel over
it and a ring that opens where a dragonfly has touched it.
"""
import numpy as np

from sp_layers_west_kit import image

MUD, WET = (112, 78, 52), (66, 50, 44)
DEEP, WATER, SKY, GLINT = (34, 62, 76), (58, 104, 118), (126, 178, 186), (232, 240, 220)
ROCK = [(150, 98, 72), (196, 136, 92)]
WIDE, FRAMES = 52, 16
# (first column, one past the last) of the water in each of its rows, from its far shore to its near one
ROWS = [(17, 36), (9, 43), (4, 48), (3, 47), (6, 41), (14, 30)]
# what stands behind it, upside down: (row, from, to, colour)
GIVEN_BACK = [(0, 21, 30, SKY), (1, 11, 19, SKY), (1, 27, 35, ROCK[1]), (2, 29, 34, ROCK[0]), (2, 7, 12, SKY), (3, 28, 31, ROCK[0])]
# (row, where it starts, where it goes, how long it is), each for half the round
GLINTS = [(2, 8, 1, 6), (3, 40, -1, 5), (1, 36, -1, 4)]
RING, OPENS, LASTS = (19, 3), 6, 8


def water(values, frame):
    for y, (first, last) in enumerate(ROWS):
        values[y + 1, first - 3:last + 3] = (*MUD, 255)
        values[y + 1, first - 1:last + 1] = (*WET, 255)
        values[y + 1, first:last] = (*(WATER if 0 < y < 4 else DEEP), 255)

    values[len(ROWS) + 1, 17:28] = (*WET, 255)
    for row, first, last, colour in GIVEN_BACK:
        # each stroke slips a pixel aside, and back, not all at once
        slip = int((frame + row * 5) % FRAMES < FRAMES // 2)
        values[row + 1, first + slip:last + slip, :3] = colour


def glints(values, frame):
    for i, (row, start, way, long) in enumerate(GLINTS):
        step = (frame + i * 6) % FRAMES
        if step < 11:
            grown = min(long, 2 + step, 12 - step)
            at = start + way * step
            values[row + 1, at:at + grown, :3] = GLINT


def ring(values, frame):
    """an ellipse one pixel thick, wider with each frame, its far side sky and its near side bright"""
    step = frame - OPENS
    if not 0 <= step < LASTS:
        return

    middle, row = RING
    wide, tall = 2 + step * 1.7, min(2.2, 0.5 + step * 0.4)
    for turn in np.linspace(0, 2 * np.pi, 160):
        x, y = round(middle + wide * np.cos(turn)), round(row + tall * np.sin(turn))
        if 0 <= y < len(ROWS) and ROWS[y][0] <= x < ROWS[y][1]:
            values[y + 1, x, :3] = GLINT if np.sin(turn) > 0.3 and step < 5 else SKY


def sheet(frame):
    values = np.zeros((len(ROWS) + 2, WIDE, 4), float)
    water(values, frame)
    glints(values, frame)
    ring(values, frame)

    return image(values)


def build():
    return {f'ra-wash-{frame}': sheet(frame) for frame in range(FRAMES)}
