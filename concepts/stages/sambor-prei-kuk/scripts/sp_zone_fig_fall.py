"""What falls past the hero on his way down from the Fig Ruin into the Dig, drawn flat from the side in
the ruin's own brick: single bricks, pairs still in their mortar and broken halves, each lit along its
top, cool along its foot, so they read as the brick of the shaft and not as painted cubes.
Used by `sp_ride_fall.py` for `fall-debris.png`."""
import numpy as np
from PIL import Image

EDGE = (34, 30, 34)
MORTAR = (72, 62, 58)
TONES = [[(176, 128, 88), (140, 96, 68), (108, 76, 60), (70, 78, 84)], [(160, 116, 79), (128, 88, 64), (98, 70, 58), (64, 74, 80)]]
# (bricks across, bricks down, a corner broken off)
SHAPES = [(1, 1, False), (2, 1, False), (1, 1, True), (2, 2, True), (1, 2, False), (3, 1, True)]
BRICK = (8, 4)


def chunk(across, down, broken, tones):
    width, height = across * (BRICK[0] + 1) + 1, down * (BRICK[1] + 1) + 1
    values = np.zeros((height, width, 4), np.uint8)
    values[...] = (*MORTAR, 255)
    for row in range(down):
        shift = row % 2 * 4
        for x in range(1, width - 1):
            joint = (x + shift) % (BRICK[0] + 1) == 0
            for y in range(row * (BRICK[1] + 1) + 1, (row + 1) * (BRICK[1] + 1)):
                step = y - row * (BRICK[1] + 1) - 1
                tone = tones[0] if step == 0 else tones[2] if step == BRICK[1] - 1 else tones[1]
                values[y, x] = (*(MORTAR if joint else tone), 255)

    if broken:
        for y in range(height // 2 + 1):
            values[y, width - 1 - (height // 2 - y) // 1:] = 0

    solid = values[..., 3] > 0
    edge = solid & ~(np.roll(solid, 1, 0) & np.roll(solid, -1, 0) & np.roll(solid, 1, 1) & np.roll(solid, -1, 1))
    values[edge] = (*EDGE, 255)
    values[-1, 1:-1][solid[-1, 1:-1]] = (*tones[3], 255)
    values[edge & (np.arange(height)[:, None] == 0)] = (*EDGE, 255)

    return Image.fromarray(values, 'RGBA')


def side_chunks():
    return [chunk(*shape, TONES[i % 2]) for i, shape in enumerate(SHAPES)]
