"""The underside of the brick mass over the Cellars' squeeze (round-1 review, Cellars terrain 3): a
course of arch stones along its foot, wedged out from a keystone in the middle, and one iron pipe
hung under it on two straps, a rust streak where it weeps. The game drips water off it.
"""
import numpy as np
from PIL import Image

# the cellar kit's own stone and iron, darkest to palest
JOINT = (37, 41, 50)
STONE = (70, 89, 92)
STONE_LIT = (91, 110, 115)
STONE_PALE = (120, 138, 138)
IRON = (52, 70, 70)
IRON_LIT = (96, 118, 118)
RUST = (104, 74, 68)

ARCH_ROWS = 8
PIPE_TOP = 11


def stone_edges(width, keystone=10):
    middle = width // 2
    edges = [middle - keystone // 2, middle + keystone // 2]

    x = middle - keystone // 2
    while x > 8:
        x -= 8 + (x % 3 == 0)
        edges.append(x)

    x = middle + keystone // 2
    while x < width - 8:
        x += 8 + (x % 3 == 0)
        edges.append(x)

    return sorted(edges), middle


def arch_course(values, width):
    rng = np.random.default_rng(11)
    edges, middle = stone_edges(width)
    values[:ARCH_ROWS, :, :3] = STONE
    values[:ARCH_ROWS, :, :3] += rng.integers(-6, 7, (ARCH_ROWS, width, 1))
    values[0, :, :3] = JOINT
    values[:ARCH_ROWS + 2, :, 3] = 0
    values[:ARCH_ROWS, :, 3] = 255

    for left, right in zip([0, *edges], [*edges, width]):
        foot = ARCH_ROWS - 1 + (left // 8) % 2
        values[foot, left:right, :3] = STONE_LIT
        values[foot, left:right, 3] = 255

    values[1:ARCH_ROWS + 2, middle - 4:middle + 4, :3] = STONE_LIT
    values[ARCH_ROWS + 1, middle - 4:middle + 4, :3] = STONE_PALE
    values[1:ARCH_ROWS + 2, [middle - 5, middle + 4], :3] = JOINT
    values[1:ARCH_ROWS + 2, middle - 5:middle + 5, 3] = 255

    for edge in edges:
        lean = -1 if edge < middle else 1
        for y in range(ARCH_ROWS + 1):
            x = edge + lean * (y // 3)
            if 0 <= x < width and values[y, x, 3]:
                values[y, x, :3] = JOINT


def pipe(values, width):
    values[PIPE_TOP:PIPE_TOP + 3, 4:width - 4, :3] = IRON
    values[PIPE_TOP, 4:width - 4, :3] = IRON_LIT
    values[PIPE_TOP + 2, 4:width - 4, :3] = JOINT
    values[PIPE_TOP:PIPE_TOP + 3, 4:width - 4, 3] = 255

    for x in range(10, width - 6, 36):
        values[PIPE_TOP - 1:PIPE_TOP + 4, x:x + 2, :3] = IRON_LIT
        values[PIPE_TOP - 1:PIPE_TOP + 4, x:x + 2, 3] = 255

    for x in (22, width - 24):
        values[ARCH_ROWS - 1:PIPE_TOP, x, :3] = JOINT
        values[ARCH_ROWS - 1:PIPE_TOP, x, 3] = 255

    for x in (30, 67, 93):
        values[PIPE_TOP + 1:PIPE_TOP + 3, x, :3] = RUST


def underside(width=112):
    values = np.zeros((PIPE_TOP + 4, width, 4), dtype=int)
    arch_course(values, width)
    pipe(values, width)

    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8), 'RGBA')
