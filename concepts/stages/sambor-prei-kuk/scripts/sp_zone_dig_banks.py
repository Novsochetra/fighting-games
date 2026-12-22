"""The two ends of the Dig's seep pool: broken stones and a root in its water, so it ends on no ruled edge.

dig-bank   180 x 44, laid at x 244 and row 172 in front of the water (x 264 to 392, its surface row 196):
           each stone wet and dark at the water, a broken line of foam round it, lost in the deep under it

Run after sp_zone_dig_pieces.py: ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_dig_banks.py
"""

import numpy as np

from sp_zone_dig_draw import ROOT, SHADE, fill, lay, lit_edges, save

LEFT, TOP, SURFACE = 244, 172, 196
WET = np.array([22, 48, 55], float)
FOAM, FOAM_DIM = (156, 196, 184), (94, 142, 136)
# those that lie wholly under it, over the straight foot of either bank
SUNK = [
    (247, 207, (36, 12), (64, 300)), (252, 199, (31, 10), (15, 300)), (259, 203, (13, 9), (64, 360)), (256, 211, (17, 9), (60, 330)),
    (381, 208, (30, 11), (66, 330)), (377, 199, (28, 11), (18, 90)), (386, 204, (16, 10), (64, 280)),
]
# each stone: its left edge and top row in the zone, its size, and where in the kit's fill it is cut from
STONES = [
    (252, 180, (30, 17), (64, 268)), (264, 189, (22, 14), (15, 356)), (276, 194, (14, 9), (60, 330)),
    (383, 184, (28, 16), (66, 300)), (373, 191, (20, 13), (18, 60)), (365, 195, (13, 8), (62, 420)),
]


def rounded(size, random):
    """A broken stone's outline: round-shouldered, a corner knocked off, its edge chewed."""
    height, width = size
    ys, xs = np.mgrid[:height, :width].astype(float)
    middle = width * random.uniform(0.42, 0.58)
    across = np.abs(xs - middle) / np.where(xs < middle, middle, width - middle)
    up = np.clip((height * 0.62 - ys) / (height * 0.62), 0, 1)
    chewed = np.repeat(random.uniform(-0.12, 0.06, width // 3 + 1), 3)[:width]
    shape = across ** 2.6 + up ** 2.6 <= 1 + chewed[None]
    corner = random.uniform(4, 8)

    return shape & (xs + ys * 0.8 >= corner)


def stone(size, at, random):
    height, width = size
    piece = fill()[at[0]:at[0] + height, at[1]:at[1] + width].copy()
    piece[..., :3] = piece[..., :3] * 0.95 + 10
    piece[..., 3] = np.where(rounded(size, random), 255, 0)

    return lit_edges(piece, 30)


def under_water(canvas):
    """Damp to three rows over the surface, then the water's own colour over it, and gone six rows down."""
    row = SURFACE - TOP
    solid = canvas[..., 3] > 0
    canvas[row - 3:row, :, :3] = canvas[row - 3:row, :, :3] * 0.5 + SHADE * 0.25
    for down in range(canvas.shape[0] - row):
        share = min(1, 0.6 + 0.06 * down)
        line = canvas[row + down]
        line[:, :3] = line[:, :3] * (1 - share) + WET * share
        line[solid[row + down], 3] = max(0, 235 - 34 * down)

    return solid[row]


def sunk(canvas, random):
    """The bank goes on down in broken stones, seen through the water, darker with each row."""
    for x, y, (width, height), at in SUNK:
        piece = stone((height, width), at, random)
        ys, xs = np.mgrid[:height, :width]
        piece[((xs - width / 2 + 0.5) / (width / 2)) ** 2 + ((ys - height / 2 + 0.5) / (height / 2)) ** 2 > 1, 3] = 0
        depth = np.clip(0.42 + 0.02 * (y - SURFACE + np.arange(height)), 0, 0.8)[:, None, None]
        piece[..., :3] = piece[..., :3] * (1 - depth) * 0.8 + WET * 0.8 * depth
        lay(canvas, piece, (y - TOP, x - LEFT))


def over(upper, lower):
    share = upper[..., 3:] / 255
    both = share + lower[..., 3:] / 255 * (1 - share)
    colour = upper[..., :3] * share + lower[..., :3] * lower[..., 3:] / 255 * (1 - share)

    return np.dstack([colour / np.maximum(both, 1e-6), both * 255])


def foam(canvas, standing, random):
    """A broken pale line at the surface round every stone, longer where the water comes to it."""
    row = SURFACE - TOP
    for x in np.flatnonzero(standing != np.roll(standing, 1)):
        for reach in range(-4, 5):
            if random.random() < 0.8 - abs(reach) * 0.12:
                canvas[row, (x + reach) % canvas.shape[1]] = (*(FOAM if abs(reach) < 3 else FOAM_DIM), 230)

        for reach in range(-6, 7):
            if random.random() < 0.3:
                canvas[row + 2, (x + reach) % canvas.shape[1]] = (*FOAM_DIM, 170)


def runner(canvas, points, random):
    """A root over the stones and down into the water, lit on its upper side."""
    for (x, y), (next_x, next_y) in zip(points, points[1:]):
        steps = max(abs(next_x - x), abs(next_y - y))
        for i in range(steps):
            at = round(x + (next_x - x) * i / steps) - LEFT, round(y + (next_y - y) * i / steps) - TOP
            for down, tone in enumerate((2, 1, 0)):
                canvas[at[1] + down, at[0]] = (*ROOT[tone], 255)

            if random.random() < 0.08:
                canvas[at[1] + 3:at[1] + 6, at[0]] = (*ROOT[1], 255)


def main():
    random = np.random.default_rng(264)
    canvas = np.zeros((44, 180, 4))
    for x, y, (width, height), at in STONES:
        lay(canvas, stone((height + 6, width), at, random), (y - TOP, x - LEFT))

    runner(canvas, [(246, 182), (258, 179), (270, 183), (281, 192), (286, 200)], random)
    runner(canvas, [(403, 188), (392, 184), (384, 188), (374, 199)], random)
    standing = under_water(canvas)
    deep = np.zeros_like(canvas)
    sunk(deep, random)
    canvas = over(canvas, deep)
    foam(canvas, standing, random)
    save(canvas, 'dig-bank')


if __name__ == '__main__':
    main()
