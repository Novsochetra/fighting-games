"""The bed of the Sangker and of the pools under the clear water: stones pale on top over silt, a strip
that tiles sideways and the net of light on their tops. Taken over from Neak Pean's
np_water_stones.py and np_water_floor.py, in olive-brown river stone.

    lake-floor-0 512x36   lake-floor-light-0..7 512x36 (added)
"""
import numpy as np
from PIL import Image

from pb_air_glow import lit, threads

# what is under the water, from its deepest shade to the light on its top
SHADE = (30, 58, 50)
LOW = (58, 86, 62)
FLANK = (116, 112, 74)
PALE = (172, 156, 100)
LIT = (226, 210, 146)
RAMP = [SHADE, LOW, FLANK, PALE, LIT]


def blank(width, height):
    return np.zeros((height, width, 4), np.uint8)


def smooth(count, seed, reach):
    """A soft random line of about -1..1, `reach` px from one bump to the next."""
    rng = np.random.default_rng(seed)
    spots = np.arange(-reach, count + 2 * reach, reach)

    return np.interp(np.arange(count), spots, rng.uniform(-1, 1, len(spots)))


def boulder(width, height, seed):
    """A mask and a tone 0..4 for each of its pixels: rounder above than below, its light from the
    upper left."""
    ys, xs = np.mgrid[0:height, 0:width]
    across = (xs + 0.5) / width * 2 - 1
    down = (ys + 0.5) / height
    rough = smooth(width, seed, max(3, width // 4)) * 0.1
    solid = np.abs(across) ** 2.6 + np.clip(1 - down + rough[None], 0, 2) ** 2.4 < 1.02
    tones = np.zeros((height, width), int)
    for x in range(width):
        column = np.flatnonzero(solid[:, x])
        if not len(column):
            continue

        top, lean = column[0], across[0, x]
        depth = (np.arange(height) - top) / max(4, height - 1)
        shade = depth * 3.2 + max(0, lean - 0.15) * 1.5 + smooth(height, seed + x // 4, 4) * 0.28
        tones[:, x] = np.clip(np.round(3.7 - shade), 0, 3)
        lit = 2 if lean < -0.1 and width > 13 else 1
        tones[top : top + lit, x] = 4 if lean < 0.55 else 3

    sides = solid & ~(np.roll(solid, 1, 1) & np.roll(solid, -1, 1))
    tones[sides & (down[..., :] > 0.35)] = 0

    return solid, tones


def block(width, height, seed, lean=0):
    """A squared stone, its top course lit, a carved groove under it where it is tall enough."""
    rng = np.random.default_rng(seed)
    rise = np.round(np.arange(width) * lean / width).astype(int)
    solid = np.zeros((height + abs(lean), width), bool)
    tones = np.zeros_like(solid, int)
    for x in range(width):
        top = rise[x] - min(0, lean)
        solid[top : top + height, x] = True
        column = np.full(height, 2)
        column[: 2 if height > 6 else 1] = 4
        if height > 6:
            column[2] = 3
        if height > 9:
            column[4], column[5] = 1, 3
        column[-2:] = 1
        column[-1] = 0
        tones[top : top + height, x] = column

    tones[:, -2:] = np.minimum(tones[:, -2:], 1)
    tones[:, 0] = np.minimum(tones[:, 0], 3)
    for _ in range(max(1, width // 9)):
        x, row = int(rng.integers(1, width - 3)), int(rng.integers(3, max(4, height - 2)))
        tones[row, x : x + 2] = 1
    for x, down in ((0, 0), (width - 1, 0), (width - 1, 1)):
        if rng.random() < 0.7:
            edge = np.flatnonzero(solid[:, x])
            solid[edge[down], x] = False

    return solid, tones


def laid(canvas, stone, x, foot, ramp=RAMP):
    """Onto a strip that tiles sideways, its lowest row just above `foot`."""
    solid, tones = stone
    height, width = solid.shape
    for y in range(height):
        row = foot - height + y
        if 0 <= row < canvas.shape[0]:
            columns = np.flatnonzero(solid[y])
            canvas[row, (columns + x) % canvas.shape[1]] = [(*ramp[tone], 255) for tone in tones[y, columns]]


def hazed(share, into=(64, 96, 76)):
    """The ramp of what lies farther off in the water."""
    return [tuple(np.round(np.array(tone) * (1 - share) + np.array(into) * share).astype(int)) for tone in RAMP]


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
