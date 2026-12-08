"""Round 3's fall shaft (art/r3/fall-shaft.png), the brick shaft the heroes fall down from the
ballroom into the cellars, drawn pixel by pixel, with a copy to view (v-fall-shaft.png) in the folder
it is run from. Its brick darkens toward the cellar and toward the shaft's sides; top to bottom it
shows:

- broken joists with boards hanging from them, plaster laths on the first, and a broken iron riser
  down the right side, torn at its foot and dripping,
- a floor's edge (rows 196-216): chequer paving on a plaster slab over joists, thinning to nothing
  at its torn end, a broken beam still held at its top hanging into the shaft, laths, and a brick
  and a plaster chunk left on it,
- a doorway into a dark room in the left wall (rows 300-372): a stone frame, the room's paler floor
  and a far window, a door leaf swung into the shaft with its brass handle, a stub of landing,
- a pipe run across the shaft (rows 440-447) meeting the riser: flanges, a valve wheel, two wall
  brackets and a drip from the second flange,
- the cellar vault's crown across the foot, broken open in the middle, broken stones at its lips.
"""
import math
import random
from pathlib import Path

import numpy as np
from PIL import Image

OUT = Path(__file__).resolve().parents[1] / 'art/r3'
WIDTH, HEIGHT = 384, 684


def brick_wall(height, width=WIDTH, seed=3):
    rng = random.Random(seed)
    wall = np.zeros((height, width, 3), 'uint8')
    colours = [(72, 52, 54), (60, 46, 50), (80, 58, 56), (66, 50, 52)]
    mortar = (28, 34, 40)
    for course in range(0, height // 4 + 2):
        offset = 0 if course % 2 == 0 else 4
        for brick in range(-1, width // 8 + 2):
            colour = colours[rng.randrange(4)] if rng.random() > 0.14 else (56, 74, 78)
            for row in range(3):
                y = course * 4 + row
                if y >= height:
                    continue

                for column in range(7):
                    x = brick * 8 + offset + column
                    if 0 <= x < width:
                        wall[y, x] = tuple(min(255, int(channel * (1.1 if row == 0 else 1))) for channel in colour)

        y = course * 4 + 3
        if y < height:
            wall[y, :] = mortar

        for brick in range(-1, width // 8 + 2):
            x = brick * 8 + offset + 7
            for row in range(3):
                if course * 4 + row < height and 0 <= x < width:
                    wall[course * 4 + row, x] = mortar

    return wall


wall = brick_wall(HEIGHT).astype(float)
down = np.arange(HEIGHT)[:, None, None] / HEIGHT
across = np.arange(WIDTH)[None, :, None]
wall *= (0.92 - 0.25 * down)
wall *= 1 - 0.18 * np.abs(across - 192) / 192
image = Image.fromarray(wall.clip(0, 255).astype('uint8'))
pixels = image.load()
TIMBER = [(46, 38, 34), (74, 58, 48), (107, 84, 66), (141, 116, 88)]


def beam(x0, x1, y, thickness=9, ragged_right=True, seed=0):
    rng = random.Random(seed)
    for row in range(thickness):
        jag = rng.randint(0, 6)
        start, end = (x0, x1 - jag) if ragged_right else (x0 + jag, x1)
        for x in range(start, end):
            colour = TIMBER[2] if row == 0 else (TIMBER[0] if row == thickness - 1 else TIMBER[1])
            if row in (3, 6) and (x * 7 + row) % 11 < 7:
                colour = TIMBER[0]

            pixels[x, y + row] = colour

    for x in range(x0, x1):
        for shadow in range(3):
            if y + thickness + shadow < HEIGHT:
                pixel = pixels[x, y + thickness + shadow]
                pixels[x, y + thickness + shadow] = tuple(int(channel * 0.6) for channel in pixel)


beam(0, 150, 46, seed=1)
beam(250, 384, 84, ragged_right=False, seed=2)


def board(x, y, length, angle, width=3):
    dx, dy = math.cos(angle), math.sin(angle)
    for step in range(length):
        for layer in range(width):
            board_x = int(x + dx * step - dy * layer)
            board_y = int(y + dy * step + dx * layer)
            if 0 <= board_x < WIDTH and 0 <= board_y < HEIGHT:
                pixels[board_x, board_y] = TIMBER[2] if layer == 0 else (TIMBER[1] if layer < width - 1 else TIMBER[0])


board(60, 56, 44, 1.25)
board(96, 56, 30, 1.05)
board(126, 56, 52, 1.45)
board(300, 94, 40, 1.9)
board(270, 94, 26, 2.2)

for x in range(8, 60, 6):
    for lath_y in range(55, 61):
        pixels[x, lath_y] = (170, 180, 165)
        pixels[x + 1, lath_y] = (140, 152, 140)

IRON = [(28, 44, 48), (43, 65, 70), (63, 91, 95), (95, 127, 127)]
for y in range(120, 470):
    for offset, colour in enumerate([IRON[1], IRON[3], IRON[2], IRON[1], IRON[0], IRON[0]]):
        pixels[322 + offset, y] = colour

    if (y * 13) % 97 < 6:
        pixels[324, y] = (148, 72, 44)

for collar_y in (150, 260, 370):
    for y in range(collar_y, collar_y + 7):
        for x in range(316, 334):
            pixels[x, y] = IRON[2] if y == collar_y else (IRON[0] if y == collar_y + 6 else IRON[1])

    pixels[318, collar_y + 3] = IRON[3]
    pixels[331, collar_y + 3] = IRON[3]

for offset in range(6):
    for x in range(322 + offset // 2, 328 - offset // 3):
        pixels[x, 470 + offset] = IRON[0] if offset > 3 else IRON[1]

for y in range(482, 560, 9):
    pixels[325, y] = (150, 190, 190)


def rect(x0, y0, x1, y1, colour):
    for y in range(max(0, y0), min(HEIGHT, y1)):
        for x in range(max(0, x0), min(WIDTH, x1)):
            pixels[x, y] = colour


def shade_under(x0, x1, y, rows=4):
    for row in range(rows):
        for x in range(max(0, x0), min(WIDTH, x1)):
            if y + row < HEIGHT:
                pixel = pixels[x, y + row]
                pixels[x, y + row] = tuple(int(channel * (0.55 + 0.1 * row)) for channel in pixel)


STONE = [(59, 75, 82), (86, 104, 110), (116, 135, 138), (151, 168, 168)]
PLASTER = [(205, 214, 196), (174, 187, 170), (143, 160, 148), (109, 127, 120)]
TILE = [(205, 214, 196), (47, 76, 85)]
floor_rng = random.Random(21)


def floor_edge(x0, x1, y, torn_right):
    for x in range(x0, x1):
        from_torn = (x1 - 1 - x) if torn_right else (x - x0)
        thickness = 3 + floor_rng.randint(0, 2) if from_torn < 6 else 9
        if from_torn < 2 and floor_rng.random() < 0.5:
            continue

        for row in range(thickness):
            if row < 2:
                colour = TILE[((x // 4) + row) % 2]
            elif row == 2:
                colour = PLASTER[0]
            elif row < 7:
                colour = PLASTER[1] if (x * 3 + row) % 7 else PLASTER[2]
            else:
                colour = PLASTER[3]

            pixels[x, y + row] = colour

    shade_under(x0, x1, y + 9)


floor_edge(0, 150, 196, True)
floor_edge(338, 384, 196, False)
for joist_x in (18, 62, 104):
    rect(joist_x, 205, joist_x + 7, 213, TIMBER[1])
    rect(joist_x, 205, joist_x + 7, 206, TIMBER[3])
    rect(joist_x, 212, joist_x + 7, 213, TIMBER[0])

board(148, 204, 58, 1.32, width=5)
board(160, 206, 26, 1.0)
board(120, 206, 18, 1.75)
for x in range(96, 140, 7):
    rect(x, 214, x + 1, 214 + floor_rng.randint(4, 9), PLASTER[1])

rect(22, 188, 40, 196, (110, 66, 56))
rect(22, 188, 40, 189, (140, 90, 70))
rect(44, 191, 58, 196, PLASTER[2])
rect(44, 191, 58, 192, PLASTER[0])

DOOR_X, DOOR_Y, DOOR_WIDTH, DOOR_HEIGHT = 52, 304, 40, 62
rect(DOOR_X - 5, DOOR_Y - 6, DOOR_X + DOOR_WIDTH + 5, DOOR_Y + DOOR_HEIGHT, STONE[1])
rect(DOOR_X - 5, DOOR_Y - 6, DOOR_X + DOOR_WIDTH + 5, DOOR_Y - 4, STONE[3])
rect(DOOR_X - 5, DOOR_Y - 6, DOOR_X - 3, DOOR_Y + DOOR_HEIGHT, STONE[2])
rect(DOOR_X + DOOR_WIDTH + 3, DOOR_Y - 6, DOOR_X + DOOR_WIDTH + 5, DOOR_Y + DOOR_HEIGHT, STONE[0])
rect(DOOR_X, DOOR_Y, DOOR_X + DOOR_WIDTH, DOOR_Y + DOOR_HEIGHT, (12, 22, 27))
for y in range(DOOR_Y, DOOR_Y + DOOR_HEIGHT):
    for x in range(DOOR_X, DOOR_X + DOOR_WIDTH):
        if y > DOOR_Y + DOOR_HEIGHT - 12:
            pixels[x, y] = (20, 36, 42) if (x + y) % 9 else (26, 46, 52)

rect(DOOR_X + 25, DOOR_Y + 12, DOOR_X + 33, DOOR_Y + 34, (30, 52, 58))
rect(DOOR_X + 28, DOOR_Y + 12, DOOR_X + 29, DOOR_Y + 34, (12, 22, 27))
rect(DOOR_X + 25, DOOR_Y + 22, DOOR_X + 33, DOOR_Y + 23, (12, 22, 27))
for y in range(DOOR_Y + 2, DOOR_Y + DOOR_HEIGHT):
    for x in range(DOOR_X + DOOR_WIDTH - 2, DOOR_X + DOOR_WIDTH + 9):
        offset = x - (DOOR_X + DOOR_WIDTH - 2)
        colour = TIMBER[2] if offset < 2 else (TIMBER[1] if (y - DOOR_Y) % 20 > 1 else TIMBER[0])
        if offset == 10:
            colour = TIMBER[0]

        pixels[x, y] = colour

pixels[DOOR_X + DOOR_WIDTH + 6, DOOR_Y + 34] = (184, 100, 58)
pixels[DOOR_X + DOOR_WIDTH + 6, DOOR_Y + 35] = (148, 72, 44)
floor_edge(DOOR_X - 22, DOOR_X + DOOR_WIDTH + 34, DOOR_Y + DOOR_HEIGHT, True)
shade_under(DOOR_X - 22, DOOR_X + DOOR_WIDTH + 34, DOOR_Y + DOOR_HEIGHT + 9)
rect(DOOR_X - 14, DOOR_Y + DOOR_HEIGHT - 5, DOOR_X - 6, DOOR_Y + DOOR_HEIGHT, PLASTER[2])
rect(DOOR_X - 14, DOOR_Y + DOOR_HEIGHT - 5, DOOR_X - 6, DOOR_Y + DOOR_HEIGHT - 4, PLASTER[0])

PIPE_Y = 440
for x in range(0, WIDTH):
    for offset, colour in enumerate([IRON[1], IRON[3], IRON[2], IRON[2], IRON[1], IRON[0], IRON[0]]):
        pixels[x, PIPE_Y + offset] = colour

    if (x * 11) % 53 < 5:
        pixels[x, PIPE_Y + 2] = (148, 72, 44)

shade_under(0, WIDTH, PIPE_Y + 7, 3)
for flange_x in (40, 150, 262, 322, 370):
    rect(flange_x, PIPE_Y - 2, flange_x + 5, PIPE_Y + 9, IRON[1])
    rect(flange_x, PIPE_Y - 2, flange_x + 1, PIPE_Y + 9, IRON[3])
    rect(flange_x + 4, PIPE_Y - 2, flange_x + 5, PIPE_Y + 9, IRON[0])

wheel_x, wheel_y = 206, PIPE_Y + 3
for degrees in range(0, 360, 6):
    point_x = int(wheel_x + 7 * math.cos(math.radians(degrees)))
    point_y = int(wheel_y + 7 * math.sin(math.radians(degrees)))
    pixels[point_x, point_y] = (148, 72, 44) if degrees % 90 < 45 else (110, 54, 38)

for spoke in range(-6, 7):
    pixels[wheel_x + spoke, wheel_y] = (110, 54, 38)
    pixels[wheel_x, wheel_y + spoke] = (110, 54, 38)

rect(wheel_x - 1, wheel_y - 1, wheel_x + 2, wheel_y + 2, IRON[3])
for bracket_x in (96, 300):
    rect(bracket_x, PIPE_Y + 7, bracket_x + 3, PIPE_Y + 16, IRON[0])
    rect(bracket_x - 3, PIPE_Y + 15, bracket_x + 6, PIPE_Y + 17, IRON[1])

for y in range(PIPE_Y + 9, PIPE_Y + 60, 8):
    pixels[152, y] = (150, 190, 190)


def crown(x):
    return 612 + 68 * ((x - 192) / 192) ** 2


for x in range(WIDTH):
    crown_y = int(crown(x))
    gap = abs(x - 192) < 58 + 6 * math.sin(x * 0.7)
    for y in range(crown_y, HEIGHT):
        if gap:
            pixels[x, y] = (10, 20, 24) if y > crown_y + 6 else (16, 28, 34)
        elif y < crown_y + 16:
            offset = y - crown_y
            segment = (x + int((x - 192) * 0.05 * offset)) // 14
            colour = STONE[2] if offset < 2 else (STONE[1] if offset < 12 else STONE[0])
            if (x + int((x - 192) * 0.04 * offset)) % 14 == 0:
                colour = STONE[0]

            pixels[x, y] = colour
        else:
            pixels[x, y] = (14, 26, 31)

for lip_x, direction in ((132, 1), (250, -1)):
    for offset in range(10):
        for j in range(8 - offset // 2):
            point_x = lip_x + direction * offset
            point_y = int(crown(point_x)) + j + offset // 3
            if 0 <= point_x < WIDTH and point_y < HEIGHT:
                pixels[point_x, point_y] = STONE[1] if j < 2 else STONE[0]

image = image.quantize(48, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert('RGB')
image.save(OUT / 'fall-shaft.png')
image.save('v-fall-shaft.png')
