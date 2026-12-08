"""The hotel's tall shaft the goods lift rides down, art/shaft-hotel-long.png, built from the
painting `bk-shaft-hotel` in ~/ComfyUI-Shared/output/bokor: a drawn brick wall 384 wide, the
painting's rails and drainpipe run its whole height, and its four rooms (attic, corridor, lobby,
kitchen) set into it top to bottom with brick between, each faded in at its sides and ends through
an ordered dither, and each room's iron floor band carried on out to the wall's edges. 64 colours.
It prints where each room landed and also writes v-hotel-shaft.png, a copy to view, to the folder it
is run from.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bk_hotel_shaft.py
"""
import random
from pathlib import Path

import numpy as np
from PIL import Image

ART = Path(__file__).resolve().parents[1] / 'art'
PAINTING = Path.home() / 'ComfyUI-Shared/output/bokor/bk-shaft-hotel_00001_.png'
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 + 1 / 32
WIDTH = 384
PAINTED_WIDTH = 230
# where the painting, at 230 wide, sits in the wall
LEFT = 77
ROOMS = [('attic', 0, 102), ('corridor', 102, 210), ('lobby', 210, 322), ('kitchen', 322, 410)]
GAP, TOP, BOTTOM = 96, 60, 60
FLOOR_ROWS = 14
BRICKS = [(89, 55, 54), (72, 46, 49), (96, 62, 58), (80, 52, 52)]
STONE_BRICK = (71, 64, 68)
MORTAR = (34, 28, 38)


def lay_course(wall, course, rng):
    height = wall.shape[0]
    offset = 0 if course % 2 == 0 else 4
    for brick in range(-1, WIDTH // 8 + 2):
        colour = BRICKS[rng.randrange(4)] if rng.random() > 0.1 else STONE_BRICK
        for row in range(3):
            y = course * 4 + row
            if y >= height:
                continue

            lit = tuple(min(255, int(value * (1.12 if row == 0 else 1))) for value in colour)
            for column in range(7):
                x = brick * 8 + offset + column
                if 0 <= x < WIDTH:
                    wall[y, x] = lit

    if course * 4 + 3 < height:
        wall[course * 4 + 3, :] = MORTAR

    for brick in range(-1, WIDTH // 8 + 2):
        x = brick * 8 + offset + 7
        for row in range(3):
            if course * 4 + row < height and 0 <= x < WIDTH:
                wall[course * 4 + row, x] = MORTAR


def brick_wall(height, seed=1):
    rng = random.Random(seed)
    wall = np.zeros((height, WIDTH, 3), 'uint8')
    for course in range(0, height // 4 + 2):
        lay_course(wall, course, rng)

    return wall


def darkened_down(wall):
    share = np.arange(wall.shape[0])[:, None, None] / wall.shape[0]

    return (wall.astype(int) * (1 - 0.12 * share)).astype(int)


def run_rails(wall, painting):
    # the corridor's rows hold the rails and pipe clear of any floor, so they tile cleanly
    rails = painting[122:190]
    rows = rails[np.arange(wall.shape[0]) % rails.shape[0]]
    wall[:, LEFT + 4:LEFT + 40] = rows[:, 4:40]
    wall[:, LEFT + 192:LEFT + 218] = rows[:, 192:218]


def set_room(wall, painting, first, last, top):
    height = last - first
    rows = np.arange(height)[:, None]
    columns = np.arange(PAINTED_WIDTH)[None, :]
    sides = np.where((columns < 62) | (columns > 167), (np.minimum(columns - 40, 189 - columns) + 0.5) / 22, 1)
    ends = (np.minimum(rows, height - 1 - rows) + 0.5) / 10
    cover = np.maximum(np.minimum(np.minimum(1, sides), ends), 0)

    shown = BAYER[(top + rows) % 4, (LEFT + columns) % 4] < cover
    shown |= ((columns >= 4) & (columns < 40)) | ((columns >= 192) & (columns < 218))
    room = wall[top:top + height, LEFT:LEFT + PAINTED_WIDTH]
    room[shown] = painting[first:last][shown]


def carry_floor(wall, top, rows):
    band = wall[top:top + rows, LEFT + 60:LEFT + 92].copy()
    outside = np.r_[0:LEFT, LEFT + PAINTED_WIDTH:WIDTH]
    wall[top:top + rows, outside] = band[:, outside % 32]


def set_rooms(wall, painting):
    iron_floor = painting[309:322]
    places = {}
    top = TOP
    for i, (name, first, last) in enumerate(ROOMS):
        set_room(wall, painting, first, last, top)
        places[name] = (top, top + last - first)

        if name == 'kitchen':
            # the kitchen's foot is the painting's own foot, so the lobby's iron floor is laid under it
            floor = top + last - first
            wall[floor:floor + len(iron_floor), LEFT:LEFT + PAINTED_WIDTH] = iron_floor
            carry_floor(wall, floor, len(iron_floor))
        else:
            carry_floor(wall, top + last - first - FLOOR_ROWS, FLOOR_ROWS)

        top += last - first + (FLOOR_ROWS if name == 'kitchen' else 0) + (GAP if i < 3 else 0)

    return places


def main():
    painting = np.asarray(Image.open(PAINTING).convert('RGB').resize((PAINTED_WIDTH, 410), Image.NEAREST)).astype(int)
    height = TOP + sum(last - first for _, first, last in ROOMS) + GAP * 3 + FLOOR_ROWS + BOTTOM
    wall = darkened_down(brick_wall(height))
    run_rails(wall, painting)
    places = set_rooms(wall, painting)

    shaft = Image.fromarray(wall.clip(0, 255).astype('uint8')).quantize(
        64, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert('RGB')
    shaft.save(ART / 'shaft-hotel-long.png')
    print(shaft.size, places)
    shaft.save('v-hotel-shaft.png')


if __name__ == '__main__':
    main()
