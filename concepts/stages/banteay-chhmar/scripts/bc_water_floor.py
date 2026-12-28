"""The floor of the lake under its clear water (the way is Neak Pean's): a strip that tiles sideways,
laid before the walls and under the tint. Silt between every 128 columns, pale fallen blocks on it.

    lake-floor-0         512 x 36   its last row is one colour
    lake-floor-light-0..7  512 x 36 the net of light, on the tops of those stones alone; added
"""
import numpy as np
from PIL import Image

from bc_water_light import lit, threads
from bc_water_stones import FLANK, LOW, SHADE, blank, block, boulder, hazed, laid

WIDTH, HEIGHT, CELL = 512, 36, 128
SILT = 15
FRAMES = 8
# (offset in its cell, width, height, how far under the silt's line its foot is, kind)
CELLS = [
    [(14, 22, 11, 3, 'b'), (33, 13, 7, 5, 'b'), (52, 30, 9, 4, 'k'), (78, 10, 5, 6, 'b'), (86, 26, 13, 4, 'b')],
    [(10, 12, 6, 4, 'b'), (30, 34, 14, 4, 'b'), (60, 16, 8, 6, 'b'), (84, 24, 8, 3, 'k'), (104, 12, 6, 6, 'b')],
    [(16, 27, 8, 3, 'k'), (22, 20, 7, 7, 'k'), (54, 18, 9, 4, 'b'), (70, 28, 12, 5, 'b'), (102, 13, 6, 4, 'b')],
    [(12, 18, 9, 4, 'b'), (28, 11, 6, 6, 'b'), (46, 14, 7, 3, 'b'), (64, 32, 10, 5, 'k'), (92, 21, 11, 4, 'b')],
]
LEANS = [0, 2, -2, 1, 0, -1, 3]


def silt_line():
    turn = np.arange(WIDTH) * 2 * np.pi / CELL
    waves = 1.2 * np.cos(turn) + 0.9 * np.sin(turn * 2 + 1)

    return np.round(SILT + waves).astype(int)


def lay_silt(canvas, line):
    for x, top in enumerate(line):
        canvas[top:, x] = (*SHADE, 255)
        canvas[top, x] = (*LOW, 255)
        if (x * 5 + top) % 23 < 9:
            canvas[min(HEIGHT - 2, top + 3 + (x // 23) % 5), x] = (*LOW, 255)

    canvas[-1] = (*SHADE, 255)


def lay_growth(canvas, line, seed=77):
    """Pebbles, and short weed that bends with the drift of the water."""
    rng = np.random.default_rng(seed)
    for at in range(3, WIDTH, 7):
        x, kind = at + int(rng.integers(0, 4)), rng.random()
        top = line[x % WIDTH]
        if kind < 0.3:
            canvas[top - 1, [x % WIDTH, (x + 1) % WIDTH]] = (*FLANK, 255)
            canvas[top, [x % WIDTH, (x + 1) % WIDTH]] = (*SHADE, 255)
        elif kind < 0.62:
            for blade in range(2):
                tall = int(rng.integers(3, 7))
                for up in range(tall):
                    bend = (up * up) // 9
                    canvas[top - 1 - up, (x + blade * 2 + bend) % WIDTH] = (*(FLANK if up > tall - 3 else LOW), 255)


def stones_behind(canvas, line, seed=60):
    rng = np.random.default_rng(seed)
    ramp = hazed(0.5)
    for cell in range(WIDTH // CELL):
        for x in (26, 47, 70, 98):
            wide, tall = int(rng.integers(12, 25)), int(rng.integers(7, 13))
            at = cell * CELL + x + int(rng.integers(-5, 6))
            laid(canvas, boulder(wide, tall, seed + at), at - wide // 2, line[at % WIDTH] + 2, ramp)


def stones_before(canvas, line):
    tops = np.zeros(canvas.shape[:2], bool)
    for cell, stones in enumerate(CELLS):
        for i, (x, wide, tall, under, kind) in enumerate(stones):
            at, seed = cell * CELL + x, 200 + cell * 17 + i
            stone = block(wide, tall, seed, LEANS[seed % 7]) if kind == 'k' else boulder(wide, tall, seed)
            foot = line[(at + wide // 2) % WIDTH] + under
            laid(canvas, stone, at, foot)
            mark_tops(tops, stone, at, foot)

    return tops


def mark_tops(tops, stone, x, foot):
    """The rows of a stone that lie open to the light; what a later stone covers is taken off."""
    solid, tones = stone
    height, width = solid.shape
    for y in range(height):
        row = foot - height + y
        columns = np.flatnonzero(solid[y])
        tops[row, (columns + x) % WIDTH] = tones[y, columns] >= 2


def floor():
    canvas = blank(WIDTH, HEIGHT)
    line = silt_line()
    stones_behind(canvas, line)
    lay_silt(canvas, line)
    lay_growth(canvas, line)
    tops = stones_before(canvas, line)

    return Image.fromarray(canvas), tops


def light(tops, frame):
    net = threads(frame / FRAMES, 131, (WIDTH, HEIGHT * 2), (17, 5))[HEIGHT // 2 : HEIGHT // 2 + HEIGHT]

    return lit(net * tops * 0.6)


def build():
    ground, tops = floor()

    return {'lake-floor-0': ground, **{f'lake-floor-light-{frame}': light(tops, frame) for frame in range(FRAMES)}}


if __name__ == '__main__':
    from bc_water_tools import keep_all
    keep_all(build())
