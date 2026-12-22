"""The Dig's landing heap, its rat and its old drain (sp_zone_dig_pieces.py)."""

import numpy as np

from sp_zone_dig_draw import ROOT, SHADE, fill, lay, lit_edges

BRICK = [(40, 30, 34), (98, 60, 48), (138, 86, 60), (172, 116, 80)]
SLAB = [(30, 36, 44), (76, 76, 74), (110, 106, 96), (140, 132, 114)]
WATER = [(10, 16, 22), (18, 36, 42), (34, 70, 74), (66, 124, 120), (140, 204, 190)]

RAT = [
    '..e...........',
    '.hhbb.........',
    'kbbbbbbb......',
    '.dbbbbbbtt....',
    '..f..f...ttt..',
]
RAT_TONES = {'e': (150, 112, 104), 'h': (112, 100, 88), 'b': (72, 64, 60), 'k': (12, 12, 16),
             'd': (44, 40, 42), 'f': (128, 100, 92), 't': (122, 96, 88)}


def mound(width, height, random):
    """A heap's outline: a broad hill with a lump on its shoulder, its rim broken by clods."""
    xs = np.arange(width)
    main = height * np.clip(1 - ((xs - width * 0.42) / (width * 0.5)) ** 2, 0, 1) ** 0.7
    lump = height * 0.55 * np.clip(1 - ((xs - width * 0.8) / (width * 0.18)) ** 2, 0, 1) ** 0.6
    tops = np.maximum(main, lump) + np.repeat(random.integers(-4, 3, width // 3 + 1), 3)[:width]
    rows = np.arange(height)[:, None]

    return rows >= height - np.clip(tops, 0, height)[None]


def fresh(shape, at, against=None):
    """The kit's earth turned up fresh: warmer and lighter, in `shape`, lit at its edges, but not where it
    lies `against` the ground's own steps."""
    height, width = shape.shape
    texture = fill()[at[0]:at[0] + height, at[1]:at[1] + width].copy()
    texture[..., :3] = texture[..., :3] * np.array([1.3, 1.12, 0.92]) + np.array([20, 8, 0])
    whole = shape if against is None else shape | against
    texture[..., 3] = np.where(whole, 255, 0)
    lit = lit_edges(texture, 44)
    lit[..., 3] = np.where(shape, 255, 0)

    return lit


def bats(out, shape, random, count):
    height, width = shape.shape
    for _ in range(count):
        y, x = int(random.integers(14, height - 4)), int(random.integers(6, width - 10))
        if shape[y, x] and shape[y, x + 5]:
            bat = np.zeros((3, 5, 4))
            bat[..., :3], bat[..., 3] = BRICK[2], 255
            bat[0, :, :3], bat[:, 0, :3], bat[-1, :, :3] = BRICK[3], BRICK[3], BRICK[0]
            lay(out, bat, (y, x))


def heap(random):
    width, height = 104, 40
    shape = mound(width, height, random)
    out = fresh(shape, (100, 300))
    bats(out, shape, random, 9)
    slab(out, (height - 16, 58))
    for x in (22, 40, 70, 88):
        torn_root(out, x, shape, random)

    return out


def slab(canvas, at):
    """A broken paving slab on its edge in the heap, lit along its top."""
    top, left = at
    for i in range(22):
        lift = i // 4
        for j in range(6):
            tone = SLAB[3] if j == 0 else SLAB[2] if j < 3 else SLAB[1]
            canvas[top - lift + j, left + i, :3], canvas[top - lift + j, left + i, 3] = tone, 255

        canvas[top - lift + 6, left + i, :3] = SLAB[0]


def torn_root(canvas, x, shape, random):
    """A root torn out with the earth: up out of the heap and over, its end frayed."""
    y = int(np.argmax(shape[:, x])) + 2
    lean = int(random.choice([-1, 1]))
    for i in range(int(random.integers(8, 15))):
        for dx, tone in ((0, 2), (1, 1)):
            if 0 <= y < canvas.shape[0] and 0 <= x + dx < canvas.shape[1]:
                canvas[y, x + dx, :3], canvas[y, x + dx, 3] = ROOT[tone], 255

        y -= 1 if i < 6 else int(random.integers(0, 2))
        x += lean if i % 2 else 0


def rat():
    out = np.zeros((len(RAT), len(RAT[0]), 4))
    for y, line in enumerate(RAT):
        for x, key in enumerate(line):
            if key in RAT_TONES:
                out[y, x, :3], out[y, x, 3] = RAT_TONES[key], 255

    return out


def drain(random):
    """A brick arch into the earth under the floor, water glinting at its foot from a lamp inside."""
    width, height = 40, 26
    ys, xs = np.mgrid[:height, :width].astype(float)
    outer = ((xs - 19.5) / 19.5) ** 2 + ((ys - height) / height) ** 2 <= 1
    inner = ((xs - 19.5) / 13) ** 2 + ((ys - height) / (height - 7)) ** 2 <= 1
    out = np.zeros((height, width, 4))
    angle = np.arctan2(height - ys, xs - 19.5)
    joints = (np.rint(angle / np.pi * 9) - angle / np.pi * 9) ** 2 < 0.02
    out[outer & ~inner, :3], out[outer & ~inner, 3] = BRICK[2], 255
    out[outer & ~inner & joints, :3] = BRICK[0]
    depth = np.clip((ys - 6) / (height - 6), 0, 1)
    for i, tone in enumerate(WATER[:3]):
        band = inner & (depth >= i / 3)
        out[band, :3], out[band, 3] = tone, 255

    out[inner & (ys >= height - 3), :3] = WATER[3]
    # a paler run at either side, uneven; what glints on it moves (the `dig-drain-glint-*` of the zone's air)
    out[height - 3, 9:13, :3] = out[height - 2, 23:29, :3] = np.array(WATER[3]) * 0.6 + np.array(WATER[4]) * 0.4
    # as many draws as before, so that the pieces after it come out the same
    random.integers(0, 2, 6)
    out = lit_edges(out, 30)
    out[inner & (ys < 9), :3] = SHADE

    return out
