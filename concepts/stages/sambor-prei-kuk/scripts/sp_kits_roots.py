"""Roots and creepers for the undersides, drawn pixel by pixel: no two alike, lit on the left, thinning out."""
import numpy as np

from sp_kits_timbers import timbers

WIDE = 17


def wander(rows, sway, random):
    # a slow bend, never a zigzag
    bends = np.cumsum(random.choice((-1, 0, 0, 1), rows // 3 + 2)) * sway
    at = np.interp(np.arange(rows), np.arange(len(bends)) * 3, bends)

    return np.clip(np.rint(WIDE // 2 + at - at[0]), 2, WIDE - 4).astype(int)


def strand(out, spots, thick, tones):
    """One root down the (row, column) spots: from `thick` to one pixel wide, light, body, shade."""
    light, body, shade = tones
    for i, (y, x) in enumerate(spots):
        wide = max(1, round(thick * (1 - i / len(spots)) + 0.35))
        across = [light, body, shade][:wide] if wide > 1 else [body if i % 5 else light]
        for step, tone in enumerate(across):
            if y < len(out) and 0 <= x + step < WIDE:
                out[y, x + step] = [*tone, 255]


def root(rows, tones, random, thick=2.6):
    """One long strand and a few short hairs off it high up, never two strands of a length: those read as legs."""
    out = np.zeros((rows, WIDE, 4))
    way = wander(rows, 0.9, random)
    side = random.choice((-1, 1))
    for _ in range(int(random.integers(0, 4))):
        start = int(random.integers(1, max(2, rows // 2)))
        length = int(random.integers(3, max(4, rows // 4)))
        spots = [(start + i, way[start] + side * min(3, 1 + i)) for i in range(length)]
        strand(out, spots, 1, tones)
        side = -side

    strand(out, list(enumerate(way)), thick, tones)

    return out


def creeper(rows, stem, leaves, random):
    """A thin stem with a leaf of three or four pixels every few rows, now left, now right."""
    out = np.zeros((rows, WIDE, 4))
    way = wander(rows, 0.6, random)
    out[np.arange(rows), way] = [*stem, 255]
    side = 1
    for y in range(1, rows - 1, 3):
        if random.random() < 0.85:
            light, dark = leaves[int(random.integers(len(leaves)))]
            x = way[y] + side
            out[y, [x, x + side]] = [*light, 255]
            out[y + 1, x] = [*dark, 255]
            if random.random() < 0.4:
                out[y - 1, x] = [*light, 255]

        side = -side

    return out


def hangers(spec, seed):
    """`spec`: roots and creepers as (how many, shortest, longest), and the colours of each."""
    random = np.random.default_rng(seed)
    made = []
    count, low, high = spec.get('roots', (0, 0, 0))
    made += [root(int(random.integers(low, high)), spec['bark'], random, spec.get('thick', 2.6)) for _ in range(count)]
    count, low, high = spec.get('creepers', (0, 0, 0))
    made += [creeper(int(random.integers(low, high)), spec['stem'], spec['leaves'], random) for _ in range(count)]

    return made + timbers(spec, random)
