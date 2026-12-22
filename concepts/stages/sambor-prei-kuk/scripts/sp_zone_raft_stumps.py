"""What is left of the older crossing's brick piers, standing in the moat as the rafts go by: three bare walls laid
one brick at a time (`sp_mason.py`), each with a crown, a width and a lean of its own, warm and pale toward the
sun on the left, their shade turning to teal brick by brick. Nothing on them is carved.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_raft_stumps.py; sp_zone_raft_wet.py after it
"""
from dataclasses import dataclass

import numpy as np

from sp_art import save
from sp_layers_west_kit import folded, hazed, image
from sp_mason import COURSE, Look, Wall
from sp_mason_bricks import cored, edged, laid
from sp_mason_growth import damp, moss, root, tuft
from sp_mason_wear import back_wall, cracked, crowned, knocked_out, putlogs, stained, steps, weathered

FACE = ['#1b3743', '#274c56', '#405256', '#66463c', '#8a4830', '#ae5a32', '#c6713a', '#d98e4e', '#e8b274', '#f4d8a4']
CORE = ['#17303c', '#26444c', '#443e3a', '#5c3a30', '#76402e', '#8e4c32', '#a6623e', '#bc7e52', '#d09c6e', '#e2be92']
# an older, harder burnt brick, brown with age: the red-hooded raiders land in front of it
OLD = ['#1b3743', '#274c56', '#3e4e50', '#564638', '#6c4830', '#865632', '#9e6c3c', '#b4864c', '#caa66c', '#e2cc96']
OLD_CORE = ['#17303c', '#26444c', '#3e403a', '#4e3c2e', '#604430', '#745238', '#8a6846', '#a2805a', '#b89c72', '#d0ba90']
SIDES = [(0.2, 0.98, 0.9), (0.62, 0.8, 0.56), (1.0, 0.42, 0.16)]
LAYING = [(0.2, 0.95, 0.9), (0.5, 0.8, 0.5), (1.0, 0.4, 0.14)]
# rows of clear sky over the bricks, for the grass
SKY_ROWS = 9
AIR = (176, 204, 204)


@dataclass
class Stump:
    wide: int
    tall: int
    lean: int
    seed: int
    crown: list
    behind: tuple
    grass: list
    core: dict
    gone: list
    holes: list
    cracks: list
    roots: list
    brick: tuple = (FACE, CORE)


STUMPS = {
    # split down its middle by a fig that has died since; an egret keeps to its flat left half
    'stump-low': Stump(
        44, 52, 2, 4, [(0, 1), (3, 0), (15, 3), (19, 11), (22, 24), (25, 27), (28, 15), (32, 8), (36, 12), (40, 19)],
        ([(0, 60), (17, 9), (22, 14), (30, 60)], 30), [(2, 0, 5), (33, 8, 6), (41, 19, 4), (25, 27, 4)],
        {4: (22, 30), 3: (20, 30), 2: (23, 28)}, [(5, 5, 6), (34, 4, 7)], [(9, 3)],
        [[(24, 26), (22, 34), (26, 42), (24, 51)]], [([(21, 12), (19, 24), (22, 36)], 2)],
    ),
    # broken off in steps, a course or two at a time, down to the side the span fell from
    'stump-mid': Stump(
        36, 90, 3, 11, [(0, 0), (4, 1), (11, 7), (15, 12), (21, 17), (25, 27), (31, 37)],
        ([(0, 90), (11, 3), (16, 9), (22, 90)], 24), [(6, 1, 6), (18, 13, 4), (28, 27, 5), (34, 37, 4)],
        {8: (3, 10), 7: (3, 13), 6: (5, 11)}, [(18, 12, 6), (22, 5, 7), (7, 3, 6)], [(14, 10), (25, 7)],
        [[(27, 38), (24, 50), (27, 62), (22, 76), (24, 88)]], [],
    ),
    # its facing gone from half its height over the raw core, a root let down it
    'stump-tall': Stump(
        31, 101, 4, 23, [(0, 9), (3, 4), (6, 0), (13, 5), (18, 2), (23, 11), (27, 24)],
        ([(0, 90), (4, 5), (14, 90)], 14), [(9, 1, 6), (20, 3, 5), (29, 24, 4), (2, 9, 4)],
        {16: (10, 21), 15: (7, 24), 14: (8, 26), 13: (6, 25), 12: (9, 26), 11: (12, 24), 10: (11, 21), 6: (3, 9), 5: (3, 11)},
        [(4, 9, 5), (20, 7, 6), (10, 4, 6)], [(5, 17), (19, 4)],
        [[(22, 60), (19, 72), (22, 84), (20, 100)]],
        [([(15, 4), (13, 22), (16, 40), (12, 58), (14, 78)], 3), ([(16, 38), (21, 52), (20, 66)], 1)], (OLD, OLD_CORE),
    ),
}


def laid_up(stump):
    face, core = stump.brick
    look = Look(face=face, core=core, sides=SIDES, down=LAYING, length=(6, 9), fade=0.12, uneven=0.95, seed=stump.seed)
    rough = np.random.default_rng(stump.seed).integers(0, 3, stump.tall // COURSE + 2)
    wall = laid(Wall(look, stump.wide, stump.tall, lambda y: stump.wide - int(rough[(stump.tall - 1 - y) // COURSE])))
    cored(wall, stump.core)
    weathered(wall, seed=stump.seed + 1, depth=0.8)
    knocked_out(wall, stump.gone)
    putlogs(wall, stump.holes)
    stained(wall, [(stump.wide // 3, 14, 3, 22), (stump.wide * 2 // 3, 24, 2, 20), (3, stump.tall // 3, 2, 30)], -1.1)
    for points in stump.cracks:
        cracked(wall, points)

    crowned(wall, steps(stump.crown, stump.wide))
    back_wall(wall, *stump.behind)
    for number, (points, wide) in enumerate(stump.roots):
        root(wall, points, seed=stump.seed + number, wide=wide)

    damp(wall, 20)
    foot = wall.height - 9
    moss(wall, [(1, foot, 9, 3), (stump.wide // 2, foot, 10, 3), (stump.wide - 9, foot - 9, 7, 2)], seed=stump.seed)

    return wall


def worn_away(values, seed):
    # the sunlit side is no ruled line: here and there a brick's end has gone, never a pixel by itself
    rng = np.random.default_rng(seed + 40)
    height = values.shape[0]
    for number in range(height // COURSE):
        if rng.random() < 0.34:
            top = height - COURSE * (number + 1)
            values[max(0, top):top + COURSE - 1, :int(rng.integers(1, 3))] = 0

    return values


def leant(values, lean):
    # over to the right a pixel at a time, always between two courses
    height, width = values.shape[:2]
    out = np.zeros((height, width + lean, 4))
    for y in range(height):
        shift = round(lean * ((height - 1 - y) // COURSE) * COURSE / height)
        out[y, shift:shift + width] = values[y]

    return out


def standing(stump):
    values = edged(worn_away(laid_up(stump).pixels(), stump.seed), lit=(150, 84, 58), dark=(26, 50, 60))
    # nothing under its foot, which stands in the water
    values = np.concatenate([np.zeros((SKY_ROWS, values.shape[1], 4)), values[:-1]])
    for number, (x, gone, tall) in enumerate(stump.grass):
        tuft(values, x + 1, gone + SKY_ROWS, stump.seed + number, tall=tall)

    return hazed(image(leant(values, stump.lean)), AIR, 0.03)


if __name__ == '__main__':
    for name, stump in STUMPS.items():
        done = folded(standing(stump), 26)
        done = done.crop((0, done.getbbox()[1], done.width, done.height))
        save(done, f'backdrops/sambor-prei-kuk/dress/pass-{name}.png')
        print(name, done.size)
