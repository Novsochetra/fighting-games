"""The sky over the hilltop and the plain under it: deep blue-teal, one amber band that is widest where
the sun went down, thin clouds lit from below, the first stars, and the river's last shine.
"""
import numpy as np
from PIL import Image

from pb_layers_cave_kit import joined, mirrored, placed, read

WIDE = 416
HORIZON = 93
SKY = [(0x1d, 0x48, 0x62), (0x24, 0x54, 0x6e), (0x2c, 0x61, 0x7a), (0x38, 0x70, 0x85)]
AMBER = [(0xe2, 0xa4, 0x54), (0xf0, 0xba, 0x68), (0xfb, 0xd4, 0x8c)]
STARS = [(31, 12), (74, 27), (96, 9), (128, 38), (152, 17), (171, 44), (246, 12), (263, 33), (287, 52), (322, 20), (338, 58), (361, 41), (22, 47), (395, 15)]
BRIGHT = {(152, 17), (263, 33), (74, 27)}


def edge(rng, left, right):
    # a border between two tones of the sky: level runs, a row up or down between them, never a ruled line
    rows, x = np.zeros(WIDE, int), 0
    while x < WIDE:
        run = int(rng.integers(14, 46))
        rows[x:x + run] = round(left + (right - left) * x / WIDE) + int(rng.integers(-1, 2))
        x += run

    return rows


def streaks(values, rng, line, colours, count):
    # long flat wisps of each tone lie over the other one's side, longest near the border
    above, below = colours
    for _ in range(count):
        away = int(rng.integers(1, 6))
        long = int(rng.integers(8, 58 - away * 7))
        x = int(rng.integers(-10, WIDE))
        up = rng.random() < 0.6
        row = int(line[np.clip(x, 0, WIDE - 1)]) + (-away - 1 if up else away)
        values[row, max(0, x):max(0, x + long), :3] = below if up else above


def bands(rng):
    values = np.zeros((216, WIDE, 4), np.uint8)
    values[..., :3], values[..., 3] = SKY[0], 255
    rows = np.arange(216)[:, None]
    borders = [(17, 23), (32, 42), (45, 60), (55, 77), (67, 86), (80, 94)]
    tones = [*SKY, *AMBER]

    for i, (left, right) in enumerate(borders):
        line = edge(rng, left, right)
        values[rows >= line[None]] = (*tones[i + 1], 255)
        streaks(values, rng, line, (tones[i], tones[i + 1]), 9 if i < 3 else 15)

    return values


def cloud(top, foot, left, right):
    # a bank off the painted evening: only its blue body and its lit underside, no sky between
    strip = np.asarray(read('sky-dusk', 400).crop((left, top, right, foot))).copy()
    red, green, blue = (strip[..., i].astype(int) for i in range(3))
    body = blue > red + 14
    lit = (red > blue + 88) & (green < 175)
    ash = ~body & ~lit & (red < 185) & (np.abs(red - blue) < 40)
    strip[..., 3] = np.where(body | lit | ash, 255, 0)
    strip[body, :3], strip[ash, :3], strip[lit, :3] = (0x2f, 0x5f, 0x76), (0x6e, 0x78, 0x74), (0xd8, 0x88, 0x40)
    strip[strip[..., 3] == 0] = 0

    return Image.fromarray(strip, 'RGBA')


def sky():
    values = bands(np.random.default_rng(26))
    for x, y in STARS:
        values[y, x, :3] = (0xf4, 0xec, 0xc8) if (x, y) in BRIGHT else (0xa8, 0xc4, 0xc0)

    high = cloud(78, 93, 52, 396)

    return placed(WIDE, [
        (Image.fromarray(values, 'RGBA'), 0, 0),
        (high.crop((0, 0, 344, 15)), -120, 50),
        (mirrored(cloud(91, 103, 92, 396)), 190, 62),
        (cloud(100, 109, 56, 396), 96, 76),
        (mirrored(cloud(91, 103, 92, 300)), -130, 69),
    ])


# the painted plain's colours, and what the evening leaves of them
PLAIN = [
    ((0x56, 0x8c, 0xac), (0x33, 0x68, 0x80)),
    ((0x7c, 0xac, 0xb4), (0x3f, 0x7a, 0x8a)),
    ((0x68, 0xa0, 0xb4), (0x37, 0x6e, 0x82)),
    ((0x7c, 0x9c, 0x8c), (0x3a, 0x6c, 0x78)),
    ((0x94, 0x8c, 0x5c), (0x3c, 0x66, 0x6a)),
    ((0x3c, 0x74, 0x84), (0x2a, 0x58, 0x6c)),
    ((0x24, 0x54, 0x6c), (0x1f, 0x48, 0x5c)),
    ((0x1c, 0x38, 0x50), (0x18, 0x3a, 0x4e)),
    ((0x0c, 0x18, 0x2c), (0x14, 0x30, 0x42)),
    ((0xfc, 0xc4, 0x7c), (0xff, 0xd0, 0x80)),
    ((0xe8, 0xa0, 0x48), (0xf0, 0xac, 0x54)),
    ((0xd0, 0xc8, 0xa8), (0xf4, 0xcc, 0x90)),
]


def evening(painted):
    values = np.asarray(painted).copy()
    solid = values[..., 3] > 0
    old, new = (np.array([pair[i] for pair in PLAIN], float) for i in range(2))
    away = ((values[solid][:, None, :3].astype(float) - old[None]) ** 2).sum(-1)
    values[solid, :3] = new[away.argmin(axis=1)]

    return Image.fromarray(values, 'RGBA')


def plain():
    # the wide bends come to the left, where nothing stands before them; its foot of equal palms goes
    painted = evening(read('summit-far', 392))
    over = painted.crop((0, 54, 392, 134))
    far = joined(over.crop((226, 0, 392, 80)), over.crop((8, 0, 296, 80)), 38)
    # what one sees through the hollow under the paving: the last long reach and the groves by it
    under = painted.crop((0, 96, 392, 156))

    return placed(WIDE, [(under, -92, 156), (under, 299, 156), (far, 0, HORIZON - 9)])
