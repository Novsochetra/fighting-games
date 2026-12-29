"""What hangs under the terrace (`fringe-pb-summit`): stones that have slipped and hold by a corner, the
roots that hold them, and grass that found the light from below."""
import numpy as np

from pb_kit_cave_matter import line, noise, paint, stacked
from pb_kit_summit_green import MOSS, ROOT, rooted

WIDE, TALL = 432, 44
# (left end, width, how far down it reaches, how far it tips) of each slipped stone
BLOCKS = ((8, 17, 13, 3), (27, 11, 9, -2), (63, 23, 17, -4), (88, 13, 10, 2), (131, 15, 12, -3), (176, 26, 19, 5), (205, 12, 12, -2), (219, 9, 8, 1),
          (262, 18, 14, -4), (301, 10, 9, 2), (338, 24, 16, 4), (365, 14, 11, -3), (405, 19, 13, 3))
ROOTS = ((14, 34, 1.9), (24, 20, 0.7), (57, 27, 1.2), (70, 42, 2.6), (84, 24, 0.8), (119, 17, 0.6), (141, 36, 1.8), (170, 22, 0.8), (188, 43, 2.8), (201, 28, 1.1),
         (232, 16, 0.6), (257, 27, 1.3), (272, 40, 2.2), (283, 20, 0.6), (318, 22, 0.8), (333, 30, 1.2), (351, 43, 2.5), (362, 25, 0.9), (398, 21, 0.8), (412, 38, 2.1))


def slipped(seed):
    """The stones, each a block that tips, lit on its left end and in the dark along its foot."""
    random = np.random.default_rng(seed)
    tones, kinds = np.full((TALL, WIDE), np.nan), np.zeros((TALL, WIDE), int)
    for x, wide, deep, tip in BLOCKS:
        own, sand = random.normal(0, 0.3), int(random.random() < 0.4)
        chip = int(random.integers(1, 4))
        for i in range(wide):
            foot = deep + tip * (i / wide - 0.5) - max(0, chip - i) - max(0, i - wide + 1 + chip)
            rows = np.arange(0, int(round(foot)))
            tone = np.interp(foot - rows, (0, 1, 2, 5, 10), (0.6, 1.2, 2.0, 3.0, 3.4)) + own
            tone += (1.8 if i == 0 else 0.8 if i == 1 else 0) - (1.3 if i == wide - 1 else 0.5 if i == wide - 2 else 0)
            tones[rows, (x + i) % WIDE], kinds[rows, (x + i) % WIDE] = tone, sand

    return tones + noise((WIDE, TALL), (4, 3), seed + 1) * 0.45, kinds


def earth(seed):
    """The packed earth between them, ragged, a few pixels deep."""
    deep = 6 + line(WIDE, 17, seed) * 3.4 + line(WIDE, 3, seed + 1) * 1.7
    rows = np.arange(TALL)[:, None]

    return np.where(rows < deep[None], 2.4 - rows / deep[None] * 1.7 + noise((WIDE, TALL), (3, 2), seed + 2) * 0.6, np.nan)


def tufts(seed):
    """Grass that hangs: short, in bunches, bent toward the light."""
    random, tones = np.random.default_rng(seed), np.full((TALL, WIDE), np.nan)
    for middle in (43, 52, 104, 112, 155, 244, 250, 311, 324, 385, 392):
        for _ in range(int(random.integers(4, 8))):
            x, long, lean = middle + random.uniform(-4, 4), int(random.integers(6, 15)), random.uniform(-0.35, 0.15)
            for y in range(2, long):
                tones[y, round(x + lean * y * y / long) % WIDE] = 4.3 - y / long * 1.6 + (lean < -0.1) * 0.8

    return tones


def ragged(art, seed):
    """No edge of its own against the stone over it: the first rows come and go."""
    start = (1.8 + line(WIDE, 4, seed) * 2.2 + line(WIDE, 19, seed + 1) * 1.4).clip(0, 4)
    out = art.copy()
    out[np.arange(TALL)[:, None] < start[None]] = 0

    return out


def hanging(stone):
    blocks, kinds = slipped(5)
    roots = rooted(WIDE, TALL, ROOTS, 7)
    thin = [spot for spot in ROOTS if spot[2] < 1]

    return ragged(stacked(
        paint(rooted(WIDE, TALL, [(x + 9, long * 2 // 3, 0.6) for x, long, _ in thin], 11) - 1.6, ROOT), paint(earth(3), stone[0]), paint(roots, ROOT),
        paint(blocks, stone, kinds), paint(tufts(9), MOSS), paint(rooted(WIDE, TALL, [spot for spot in ROOTS if spot[2] > 1.9], 13), ROOT),
    ), 21)
