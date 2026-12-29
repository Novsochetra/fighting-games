"""The five towers' doorways once the Bat Mother has yielded: a lamp in each, its light in the doorway,
on the steps before it and along the jambs. One picture over the towers' own, in four beats.
"""
import numpy as np
from PIL import Image

from pb_art import save

# the picture's room on the screen: its first column and row, its size
LEFT, TOP, WIDE, TALL = 0, 100, 296, 58
# each doorway on the screen: first column, last column, first row, the row under its last
DOORS = [(15, 22, 127, 143), (68, 76, 123, 141), (136, 148, 110, 136), (207, 216, 120, 139), (267, 275, 128, 144)]
GLOW = [(0x5a, 0x34, 0x22), (0x8e, 0x4c, 0x20), (0xc8, 0x74, 0x24), (0xf0, 0xa4, 0x38), (0xff, 0xd8, 0x7a)]
FLAME, HEART = (0xff, 0xc8, 0x5c), (0xff, 0xf4, 0xc8)
# how far each lamp's light reaches, beat by beat; every door begins on another beat
BEATS = [1.0, 0.93, 1.06, 0.97]


def doorway(values, door, beat):
    left, right, top, foot = door
    middle, lamp = (left + right) // 2, foot - 5
    tall = foot - top
    for y in range(top, foot):
        for x in range(left, right + 1):
            away = np.hypot((x - middle) * 1.25, y - lamp) / (tall * 0.82 * beat)
            values[y - TOP, x - LEFT] = (*GLOW[int(np.clip(4.6 - away * 5, 0, 4))], 255)

    for y, half in ((lamp - 2, 0), (lamp - 1, 0), (lamp, 1), (lamp + 1, 1)):
        values[y - TOP, middle - half - LEFT:middle + half + 1 - LEFT] = (*FLAME, 255)
    values[lamp - TOP:lamp + 2 - TOP, middle - LEFT] = (*HEART, 255)
    values[lamp + 2 - TOP:foot - TOP, middle - LEFT - 1:middle - LEFT + 2] = (0x4a, 0x2c, 0x20, 255)


def spilled(values, door):
    """What of it lies on the threshold and the steps, wider and thinner row by row."""
    left, right, top, foot = door
    for down, (out, share) in enumerate(((1, 0.62), (3, 0.42), (5, 0.24), (7, 0.12))):
        row = foot + down - TOP
        if row < TALL:
            values[row, left - out - LEFT if left > out else 0:right + out + 1 - LEFT] = (0xf0, 0x98, 0x3a, round(share * 255))
    for side in (left - 1, right + 1):
        values[foot - (foot - top) // 2 - TOP:foot - TOP, side - LEFT] = (0xf0, 0x98, 0x3a, 120)


def lamps(frame):
    values = np.zeros((TALL, WIDE, 4), np.uint8)
    for i, door in enumerate(DOORS):
        doorway(values, door, BEATS[(frame + i * 3) % len(BEATS)])
        spilled(values, door)

    return Image.fromarray(values, 'RGBA')


def build():
    for frame in range(len(BEATS)):
        save(lamps(frame), f'fx/tower-lamps-{frame}.png')
