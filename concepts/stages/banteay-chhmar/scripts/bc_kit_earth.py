"""Packed earth in a wall of rubble, and the bed of a dry lake. A bank is not stone from end to end:
whole stretches of it are laterite earth with a stone sunk in here and there, which rests the eye."""
import numpy as np

from bc_kit_tones import around, noise


def middles(labels):
    """The row and column of each stone's own middle pixel, 0's among them."""
    count = labels.max() + 1
    rows, columns = np.indices(labels.shape)
    order = np.argsort(labels.ravel(), kind='stable')
    counts = np.bincount(labels.ravel(), minlength=count)
    middle = order[np.cumsum(counts) - counts // 2 - 1]

    return rows.ravel()[middle], columns.ravel()[middle], counts


def sunk(labels, spec, seed):
    """Takes whole stones out where the bank is earth: the labels that stay, and where the earth is."""
    size = labels.shape[::-1]
    random = np.random.default_rng(seed)
    where = noise(size, spec['patch'], seed) + 0.45 * noise(size, (spec['patch'][0] / 3, spec['patch'][1] / 3), seed + 1)
    rows, columns, counts = middles(labels)
    gone = (where[rows, columns] > spec['line']) & (random.random(len(rows)) > spec['stay'])
    gone[0] = False
    out = np.where(gone[labels], 0, labels)
    earth = gone[labels]
    for _ in range(2):
        earth |= (labels == 0) & (around(earth).sum(0) >= 3)

    return out, earth


def packed(size, spec, seed):
    """Tones of packed earth: thin uneven beds, crumbs, small holes, a pebble lit on its head."""
    width, height = size
    random = np.random.default_rng(seed)
    sway = noise(size, (64, 40), seed + 1) * 3 + noise(size, (17, 30), seed + 2) * 1.1
    rows = np.arange(height)[:, None] + sway
    beds = np.random.default_rng(seed + 3).normal(0, 1, height * 2)
    bed = np.floor(rows / spec['bed']).astype(int) % len(beds)
    out = spec['body'] + beds[bed] * spec['own'] + noise(size, (6, 4), seed + 4) * spec['rough'] + noise(size, (26, 17), seed + 6) * 0.5
    out -= ((rows / spec['bed']) % 1 < 0.22) * spec['line_dark'] * (noise(size, (19, 5), seed + 5) > -0.1)
    for _ in range(spec['pebbles']):
        x, y, wide = int(random.integers(0, width)), int(random.integers(0, height)), int(random.integers(2, 5))
        for column in range(x, x + wide):
            out[y, column % width] = spec['body'] + 2.2
            out[(y + 1) % height, column % width] = spec['body'] + 0.8
            out[(y + 2) % height, column % width] = spec['body'] - 1.6
    for _ in range(spec['holes']):
        x, y = int(random.integers(0, width)), int(random.integers(0, height))
        out[y, [x, (x + 1) % width]] = spec['body'] - 2
        out[(y + 1) % height, x] = spec['body'] + 1

    return out


def under_stones(tones, labels, earth):
    """A stone that stands out of the earth throws a short shade on it, down and to the right."""
    solid = labels > 0
    near = np.roll(solid, 1, 0) | np.roll(solid, (1, 1), (0, 1))
    far = np.roll(solid, 2, 0) | np.roll(solid, (2, 1), (0, 1))

    return np.where(earth, tones - near * 1.7 - (far & ~near) * 0.9, tones)
