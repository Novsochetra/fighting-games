"""The top of a brick tower that went down in the Old Moat before it was ever dressed, leaning to the right: seen square
from the side, one face, five plain steps of bare brick laid one brick at a time (`sp_mason.py`) as the stumps beside it
are. It is laid upright, step by step, then leant over in whole courses.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_raft_pinnacle.py; sp_zone_raft_wet.py after it
"""
from dataclasses import dataclass, field

import numpy as np

from sp_art import save
from sp_layers_west_kit import folded, hazed, image
from sp_mason import COURSE, Look, Wall
from sp_mason_bricks import cored, edged, laid
from sp_mason_growth import moss, root, tuft
from sp_mason_wear import cracked, crowned, knocked_out, stained, steps, weathered
from sp_zone_raft_stumps import AIR, CORE, FACE

# one broad face to the sun, and only its last bricks turning from it
SIDES = [(0.16, 0.98, 0.92), (0.84, 0.86, 0.6), (1.0, 0.44, 0.2)]
# a row down in so many columns, a column back in so many rows
DOWN, BACK = 4, 5
WIDE, TALL = 130, 150
# the water's row in the finished picture, eight over its foot, and how far up the brick draws it
WATER, WET = 97, 15


@dataclass
class Step:
    """one step of the tower: its first column, its width, its courses, and what is broken of it"""
    left: int
    wide: int
    courses: int
    crown: list = field(default_factory=lambda: [(0, 0)])
    core: dict = field(default_factory=dict)
    gone: list = field(default_factory=list)
    cracks: list = field(default_factory=list)
    streaks: list = field(default_factory=list)


# from the foot up; the foot itself is under water
STEPS_UP = [
    Step(8, 92, 8, [(0, 11), (4, 6), (9, 1), (14, 0), (80, 0), (86, 5)], {4: (56, 72), 3: (52, 76), 2: (55, 74), 1: (60, 70)},
         [(24, 5, 6), (38, 3, 7), (12, 3, 6)], [[(34, 0), (30, 12), (36, 26), (32, 39)]], [(22, 6, 3, 20), (46, 4, 2, 24)]),
    Step(17, 74, 5, [(0, 6), (6, 0), (62, 0), (67, 6)], {2: (12, 22), 1: (9, 24)}, [(40, 3, 7), (54, 1, 6)],
         [[(25, 0), (29, 13), (24, 24)]], [(36, 2, 3, 16)]),
    Step(26, 57, 5, [(0, 1), (40, 0), (47, 5), (52, 11)], {3: (26, 37), 2: (24, 40), 1: (28, 36)}, [(9, 2, 6)], [], [(16, 2, 2, 18)]),
    Step(35, 40, 4, [(0, 10), (4, 5), (9, 0), (33, 1)], {}, [(12, 1, 6), (24, 2, 6)], [[(20, 0), (17, 9), (21, 19)]], [(28, 2, 2, 12)]),
    Step(43, 25, 4, [(0, 6), (4, 1), (8, 0), (14, 4), (19, 10), (22, 15)], {}, [(9, 1, 5)], [], []),
]
# grass on the steps: (step, how far along it, blades)
GRASS = [(0, 6, 5), (0, 83, 5), (1, 3, 5), (1, 68, 6), (2, 4, 4), (2, 50, 5), (3, 7, 5), (4, 10, 6), (4, 17, 4)]


def drowned(wall, left, top):
    # the wet is level however the tower leans: darker the nearer the water, under a pale tide line
    for y in range(wall.height):
        for x in range(wall.width):
            over = WATER - fallen_row(top + y, left + x)
            if over < WET + 2 * np.sin((left + x) / 4):
                wall.add(x, y, -0.6 - 1.5 * max(0, WET - over) / WET)
            elif over < WET + 1.4 + 2 * np.sin((left + x) / 4):
                wall.add(x, y, 0.8)


def fallen_row(row, column):
    return row - (TALL - 120) + (column - 8) // DOWN


def laid_up(number, step, top):
    tall = step.courses * COURSE
    look = Look(face=FACE, core=CORE, sides=SIDES, down=SIDES, length=(6, 9), fade=0.06, uneven=0.95, seed=31 + number)
    wall = laid(Wall(look, step.wide, tall, lambda y: step.wide - (y // COURSE) % 2))
    cored(wall, step.core)
    weathered(wall, seed=50 + number, depth=0.7)
    knocked_out(wall, step.gone)
    stained(wall, step.streaks, -1.0)
    for points in step.cracks:
        cracked(wall, points)

    crowned(wall, steps(step.crown, step.wide))
    if number == 1:
        root(wall, [(58, 0), (56, 9), (60, 17), (58, 24)], seed=4)

    moss(wall, [(4, tall - 1, 10, 3), (step.wide // 2, tall - 1, 12, 2)], seed=number)
    drowned(wall, step.left, top)

    return wall


def upright():
    canvas, top = np.zeros((TALL, WIDE, 4)), TALL
    grown = []
    for number, step in enumerate(STEPS_UP):
        top -= step.courses * COURSE
        values = laid_up(number, step, top).pixels()
        if number:
            # the step it stands on lies in its shade for a row, further where the sun is behind it
            canvas[top + len(values), step.left + 2:step.left + step.wide + 3, :3] *= 0.62

        solid = values[..., 3] > 0
        canvas[top:top + len(values), step.left:step.left + step.wide][solid] = values[solid]
        gone = steps(step.crown, step.wide)
        grown += [(step.left + along, top + gone[along] - 1, tall) for at, along, tall in GRASS if at == number]

    return canvas, grown


def leant(canvas):
    out = np.zeros_like(canvas)
    for y in range(TALL):
        back = ((TALL - 1 - y) // COURSE * COURSE) // BACK
        for x in range(WIDE):
            row, column = fallen_row(y, x), x + back
            if canvas[y, x, 3] and 0 <= row < TALL and column < WIDE:
                out[row, column] = canvas[y, x]

    return out


def fallen():
    canvas, grown = upright()
    values = edged(leant(canvas), lit=(150, 84, 58), dark=(26, 50, 60))
    for number, (x, y, tall) in enumerate(grown):
        back = ((TALL - 1 - y) // COURSE * COURSE) // BACK
        tuft(values, x + back + 1, fallen_row(y, x) + 1, 60 + number, tall=tall)

    picture = hazed(image(values[:WATER + 8]), AIR, 0.03)

    return folded(picture.crop(picture.getbbox()), 28)


if __name__ == '__main__':
    done = fallen()
    save(done, 'backdrops/sambor-prei-kuk/dress/pass-pinnacle.png')
    print('pinnacle', done.size)
