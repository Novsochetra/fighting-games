"""The noon sky over the Lion Terrace, its bands of blue and its cumulus (sp_layers_east_terrace.py lays them): heaped out of round puffs on
a flat foot, broad-topped and never pointed, so that none of them reads as a hill or as a second roof on a tower.
Each puff is lit on its upper left and shaded at its lower right, in the four tones it is given and no blend.
"""
import math

import numpy as np

# the sun's own direction on a puff (left, up, toward the eye), and where its light steps down a tone
SUN = (-0.46, -0.74, 0.49)
STEPS = (0.32, 0.02, -0.26)
# how much of a puff's light is its own and how much the whole heap's, and for one whose heads stand apart
OWN, APART = 0.55, 0.9
# each cloud's puffs from the farthest to the nearest: (from its middle, middle over its foot, half its width)
SHAPES = {
    'tower': [
        (15, 37, 8), (-14, 36, 9), (0, 35, 14), (24, 26, 11), (-26, 22, 11), (6, 24, 18), (-14, 19, 16), (36, 14, 10),
        (24, 12, 13), (-38, 10, 9), (-26, 8, 11), (45, 5, 6), (5, 8, 14), (-8, 5, 10), (36, 5, 8), (20, 4, 9), (-46, 4, 5),
    ],
    'bank': [
        (-10, 17, 9), (5, 18, 11), (20, 13, 9), (-24, 10, 9), (-8, 9, 12), (12, 8, 12), (32, 6, 7), (-36, 5, 6),
        (-20, 4, 9), (24, 4, 8), (42, 2, 4), (-45, 2, 3), (2, 4, 9),
    ],
    'low': [(-6, 6, 6), (5, 7, 7), (16, 5, 5), (-17, 4, 5), (0, 3, 7), (-26, 2, 4), (11, 2, 6), (25, 2, 4), (-12, 2, 6), (34, 1, 2)],
    # seen between the fig and the pavilion, so its heads stand apart there, each with its own shade
    'heads': [
        (8, 40, 14), (28, 37, 12), (-14, 40, 13), (42, 25, 12), (-34, 26, 12), (18, 25, 15), (0, 27, 13), (-20, 25, 14),
        (34, 15, 13), (52, 9, 8), (-46, 10, 9), (9, 11, 14), (-33, 10, 12), (-11, 12, 14), (24, 7, 11), (43, 5, 8), (-56, 4, 5),
        (1, 4, 9), (-22, 4, 9),
    ],
    'wisp': [(-4, 2, 4), (4, 3, 4), (-11, 1, 3), (11, 1, 3), (0, 1, 5), (17, 1, 2), (-17, 1, 2)],
}
# (its shape, middle, foot, scale, how far into the air's haze, turned round), the farthest first. The sky is left
# clear from 82 to 130, where the far tower's broken crown stands, and round the sanctuary's
SKYLINE = [
    ('low', 20, 118, 1.1, 0.5, False), ('low', 143, 120, 0.9, 0.5, True), ('bank', 252, 124, 0.75, 0.42, False),
    ('bank', 428, 126, 1.0, 0.45, True), ('tower', 44, 97, 0.92, 0, False), ('heads', 326, 115, 1.1, 0, False),
    ('bank', 462, 88, 1.0, 0.1, False), ('wisp', 148, 50, 1.0, 0.25, False), ('wisp', 268, 27, 1.5, 0.35, True),
]


def cumulus(shape, scale=1.0, turned=False):
    """0 clear, 1 its deepest shade up to 4 its sunlit top"""
    heads = [((-x if turned else x) * scale, up * scale, size * scale) for x, up, size in SHAPES[shape]]
    half = math.ceil(max(abs(x) + size for x, _, size in heads)) + 2
    foot = math.ceil(max(up + size for _, up, size in heads)) + 2
    tone = np.zeros((foot + 1, half * 2), int)
    share = APART if shape == 'heads' else OWN
    for x0, up, size in heads:
        for y in range(foot + 1):
            for x in range(half * 2):
                u, v = (x + 0.5 - half - x0) / size, (y + 0.5 - foot + up) / size
                # small heads on the big one
                rim = 1 + 0.06 * math.sin(math.atan2(v, u) * 6 + x0 * 1.7)
                near = (u * u + v * v) / (rim * rim)
                if near <= 1:
                    own = u * SUN[0] + v * SUN[1] + math.sqrt(1 - near) * SUN[2]
                    # the whole heap's own form counts for as much as each head's: its top and its left have the
                    # sky to themselves
                    whole = 0.95 - 1.35 * (y / foot) ** 1.6 - 0.5 * max(0, (x - half) / half)
                    tone[y, x] = 4 - sum(own * share + whole * (1 - share) < step for step in STEPS)

    return footed(tone, foot)


def footed(tone, foot):
    """a cloud's under side: flat, in its own shade, frayed a pixel here and there"""
    columns = np.nonzero(tone[foot - 1])[0]
    for x in columns:
        tone[foot - 1, x] = 1
        tone[foot - 2, x] = min(tone[foot - 2, x], 2) or 2
        tone[foot, x] = 1 if x % 11 > 3 and columns[0] + 5 < x < columns[-1] - 5 else 0

    return tone


def banded(tones, width, height, seed=5):
    """the bare sky from deep overhead to pale at the trees, whole tones and no dither. No band ends on a ruled line: its
    edge drifts up and down in short steps, and thin streaks of each lie over in the other"""
    rng = np.random.default_rng(seed)
    x = np.arange(width)
    rows = np.arange(height)[:, None]
    step = np.zeros((height, width), int)
    for band in range(1, len(tones)):
        level = 136 * ((band - 0.5) / (len(tones) - 1)) ** 1.25
        drift = 3.2 * np.sin(x / 47 + band * 1.9) + 1.8 * np.sin(x / 17 + band * 0.7)
        uneven = np.repeat(rng.integers(-1, 2, width // 7 + 1), 7)[:width]
        edge = np.rint(level + drift + uneven).astype(int)
        step += rows >= edge[None]
        for _ in range(width // 26):
            streak(step, edge, band, rng)

    return np.array(tones, float)[step]


def streak(step, edge, band, rng):
    """a thin streak of a band's own tone out over its neighbour, thinner to its ends"""
    long, away = int(rng.integers(9, 38)), int(rng.choice([-5, -4, -3, 3, 4]))
    start = int(rng.integers(0, len(edge) - long))
    row = edge[start + long // 2] + away
    if 0 <= row < len(step) - 1:
        step[row, start:start + long] = band if away < 0 else band - 1
        if long > 20:
            step[row + (1 if away < 0 else -1), start + 5:start + long - 7] = band if away < 0 else band - 1


def skyline(sky, tones, air):
    """the skyline over `sky` (an RGB array), each cloud mixed toward the air's colour by its haze"""
    for shape, middle, foot, scale, haze, turned in SKYLINE:
        tone = cumulus(shape, scale, turned)
        shades = [np.rint(np.array(one) * (1 - haze) + np.array(air) * haze) for one in tones]
        for row, column in zip(*np.nonzero(tone)):
            x, y = middle - tone.shape[1] // 2 + column, foot - tone.shape[0] + 1 + row
            if 0 <= x < sky.shape[1] and 0 <= y < sky.shape[0]:
                sky[y, x] = shades[tone[row, column] - 1]
