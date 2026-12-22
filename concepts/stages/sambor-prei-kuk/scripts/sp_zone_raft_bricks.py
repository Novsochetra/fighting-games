"""The bricks the first raft of the Old Moat's ferry carries: fresh out of the clamp, stacked by hand in uneven courses, the
sun on their upper left, one thrown on top askew, a rope over them. Called by sp_zone_raft_boats.py.
"""
import numpy as np
from PIL import Image

from sp_zone_raft_logs import ROPE

# lit edge, face, face in the shade of the next, under edge
FIRED = [
    [(246, 192, 128), (214, 132, 78), (178, 98, 62), (112, 62, 52)],
    [(236, 174, 112), (198, 114, 68), (160, 86, 56), (100, 58, 50)],
    [(228, 160, 104), (182, 100, 62), (146, 78, 54), (92, 54, 50)],
]
INK, DEEP = (38, 40, 50), (62, 54, 58)
LONG, HIGH = 9, 5
# the courses from the foot up: (first column, how many bricks)
COURSES = [(1, 4), (3, 3), (4, 3), (12, 1)]
WIDE, TALL = 39, 26


def brick(out, x, y, tones, long=LONG):
    for row in range(HIGH):
        for column in range(long):
            lit = row == 0 and column < long - 2 or column == 0 and row < HIGH - 2
            tone = 3 if row == HIGH - 1 else 0 if lit else 2 if column > long - 4 else 1
            out[y + row, x + column] = (*tones[tone], 255)


def askew(out, x, y, tones):
    # the last one, thrown on: end up, leaning on its corner
    for column in range(11):
        top = y - column // 2
        for row in range(HIGH):
            tone = 0 if row == 0 else 3 if row == HIGH - 1 else 2 if column > 7 else 1
            out[top + row, x + column] = (*tones[tone], 255)


def outlined(out):
    solid = out[..., 3] > 0
    ring = np.zeros_like(solid)
    for axis, shift in ((0, 1), (0, -1), (1, 1), (1, -1)):
        ring |= np.roll(solid, shift, axis)

    out[ring & ~solid] = (*INK, 255)

    return out


def heap():
    out = np.zeros((TALL, WIDE, 4), np.uint8)
    for number, (left, count) in enumerate(COURSES):
        y = TALL - 1 - HIGH * (number + 1)
        for i in range(count):
            x = left + i * LONG + (i + number) % 2
            # darker toward the lower right, where the heap turns from the sun
            brick(out, x, y, FIRED[min(2, (i + (number < 2)) // 2 + (i == count - 1 and count > 2))], LONG - (i + number) % 2)

    askew(out, 19, TALL - 1 - HIGH * 4 + 1, FIRED[0])
    # the joints between them lie in shade
    for row in range(1, TALL - 1):
        gaps = (out[row, :, 3] == 0) & (np.roll(out[row, :, 3], 1) > 0) & (np.roll(out[row, :, 3], -1) > 0)
        out[row, gaps] = (*DEEP, 255)

    out = outlined(out)
    for x0 in (10, 24):
        for y in range(TALL - 1 - HIGH * 3, TALL - 1):
            x = x0 + (y - 14) // 4
            if out[y, x, 3]:
                out[y, x] = (*ROPE[(y // 2) % 2], 255)

    picture = Image.fromarray(out[:-1], 'RGBA')

    return picture.crop(picture.getbbox())
