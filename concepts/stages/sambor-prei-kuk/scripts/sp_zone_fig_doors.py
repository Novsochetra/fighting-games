"""The two doorways of the Fig Ruin's near wood (`fig-near.png`), on the painting's own pixels, for
`sp_layers_east_fig.py`: the tower's door was walled up long ago with the tower's own brick, a little in from its
jambs, and lower down that wall has come through and shows the lit wood behind it; and the lone frame at the end
has a plain beam broken off over its right side (`sp_zone_fig_beam.py`), as the road before it has a carved one.
From the road in only the door's first ten rows are over the ground, so they are whole brick.

    python3 sp_zone_fig_doors.py --look
"""
import numpy as np
from PIL import Image

from sp_dress_kit import dice
from sp_zone_fig_beam import STONE, beam
from sp_zone_fig_draw import dot, looked

CARVED = 26
# the door's opening in the tower, left, top, right, foot
DOOR = (49, 132, 80, 199)
# the brick it was walled up with, in the painting's own colours: each its lit top, its body and its foot
BRICKS = [
    ((214, 116, 74), (182, 88, 58), (150, 68, 50)), ((196, 100, 64), (166, 78, 54), (136, 60, 48)),
    ((178, 88, 60), (150, 68, 50), (120, 54, 46)), ((190, 130, 86), (158, 98, 68), (126, 74, 58)),
]
JOINT, GONE = (74, 34, 38), (36, 34, 42)
MOSS = [(160, 164, 74), (112, 126, 62)]
DAY = [(250, 226, 160), (222, 168, 112)]
COURSE = 4
# what the lintel's shade leaves of the light, row by row, and the near jamb's, column by column
UNDER, BESIDE = (0.42, 0.5, 0.66, 0.8, 0.86, 0.94), (0.46, 0.6, 0.78, 0.92)
# where it has come through, course by course from the first open one: how far in from each jamb
OPENS = 6
LEFT_IN = (15, 13, 14, 10, 11, 8, 9, 12, 15, 19, 24)
RIGHT_IN = (12, 9, 6, 7, 4, 3, 1, 2, 1, 1, 1)
# bricks lost out of the whole courses: course, and how far in from the left jamb
LOST = [(3, 19)]


def walled(width, height, rng):
    """the infill, course on course of short bricks, no two joints over each other"""
    wall = np.zeros((height, width, 3))
    for at in range(-(-height // COURSE)):
        rows = [y for y in range(at * COURSE, (at + 1) * COURSE) if y < height]
        x = -int(rng.integers(1, 7)) if at % 2 else -int(rng.integers(0, 2)) - 1
        while x < width:
            long = int(rng.integers(6, 10))
            tones = BRICKS[int(rng.integers(4))]
            gone = any(at == course and x <= inset < x + long for course, inset in LOST)
            for i, y in enumerate(rows):
                for column in range(max(0, x), min(width, x + long)):
                    if i == COURSE - 1 or column == x + long - 1:
                        wall[y, column] = JOINT
                    else:
                        wall[y, column] = GONE if gone else tones[min(2, i + int(rng.random() < 0.14))]

            x += long

    return wall


def breached(ruin):
    """each course of the walled-up door ends where its own bricks did, its broken ends in the day behind"""
    values, rng = np.asarray(ruin.convert('RGBA')).copy(), dice('fig-breach')
    left, top, right, foot = DOOR
    wide, high = right - left, foot - top
    wall = walled(wide, high, rng)
    # some moss where damp comes off the lintel's end, before any shade
    for x, y in ((25, 6), (26, 6), (27, 7), (26, 7), (28, 6), (27, 11), (28, 10), (29, 10)):
        wall[y, x] = MOSS[(x + y) % 2]

    for y, share in enumerate(UNDER):
        wall[y] *= share

    # it stands a little in from the near jamb, whose shade leans with the sun
    for y in range(high):
        for x, share in enumerate(BESIDE[:2 + min(2, y // 5)]):
            wall[y, x] *= share if y >= len(UNDER) else max(share, 0.8)

    door = np.dstack([wall, np.full((high, wide), 255.0)])
    for at, (from_left, from_right) in enumerate(zip(LEFT_IN, RIGHT_IN), OPENS):
        rows = slice(at * COURSE, min(high, (at + 1) * COURSE))
        door[rows, from_left:wide - from_right] = 0
        for i, x in enumerate((from_left - 1, wide - from_right)):
            door[at * COURSE:at * COURSE + COURSE - 1, x, :3] = DAY[1]
            door[at * COURSE, x, :3] = DAY[i]

    door[(OPENS + len(LEFT_IN)) * COURSE:, :] = 0
    values[top:foot, left:right] = np.rint(door)

    return Image.fromarray(values, 'RGBA')


def plain_frame(frame):
    values, rng = np.asarray(frame.convert('RGBA')).copy(), dice('fig-plain-frame')
    values[:CARVED] = 0
    # the right post stands bare past the break, its own top worn round
    for x in range(77, 90):
        worn = 1 + (x > 86) * 2 + (x < 79)
        values[CARVED:CARVED + worn, x] = 0
        dot(values, x, CARVED + worn, STONE[0 if x < 86 else 2])

    beam(values, rng)

    return Image.fromarray(values, 'RGBA')


if __name__ == '__main__':
    from sp_layers_east_fig import FRAME, RUIN
    from sp_layers_east import cut
    from sp_zone_fig_corners import corners

    looked({'ruin': breached(corners(cut(*RUIN))), 'frame': plain_frame(cut(*FRAME))}, 6, (206, 220, 150, 255))
