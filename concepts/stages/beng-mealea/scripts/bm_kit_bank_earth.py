"""The packed red earth of the bank, its pebbles, and how the rain has eaten the laterite."""
import numpy as np

from bm_kit_matter import calmed, noise
from bm_kit_rubble_marks import mark

PEBBLES = ((0, 0, 3.4), (1, 0, 3), (0, 1, 1.7), (1, 1, 1.2))


def earth(ground, seed):
    """Flat patches with ragged edges that lie along the bed, a thin dark seam now and then, and pebbles."""
    size = ground.size
    level = noise(size, (22, 7), seed) + noise(size, (6, 3), seed + 1) * 0.6
    tones = np.select([level > 0.8, level > -0.2, level > -0.9], [2.6, 2.0, 1.5], 1.0)
    seam = np.abs(noise(size, (30, 6), seed + 2)) < 0.035
    tones[seam] -= 0.8
    random = np.random.default_rng(seed)
    width, height = size
    for x, y in zip(random.integers(0, width, 150), random.integers(2, height - 2, 150)):
        for across, down, tone in PEBBLES[:4 if (x + y) % 3 else 2]:
            tones[y + down, (x + across) % width] = tone

    return calmed(tones)


def hollows(tones, field, chosen, random):
    """Laterite wears into hollows: a few pixels of dark together, the lip under them in the light. Only the
    `chosen` stones have any, and a stone that has one has two or three of different sizes."""
    for one in chosen:
        wide, tall = field['blocks'][one][2:4]
        for _ in range(int(random.integers(1, 4))):
            x, y = random.uniform(-0.6, 0.5) * wide, random.uniform(-0.3, 0.45) * tall
            long, deep = int(random.integers(2, 5)), int(random.integers(1, 3))
            spots = [(x + i, y + j, -1.9 if j == 0 else -1.4) for i in range(long) for j in range(deep) if i or not j]
            mark(tones, field, one, spots + [(x + i, y + deep, 1.0) for i in range(1, long)])
