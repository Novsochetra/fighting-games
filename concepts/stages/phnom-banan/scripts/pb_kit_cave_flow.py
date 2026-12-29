"""Flowstone: limestone that ran down and set, shelf over shelf. Every shelf is a line that wanders across
the whole wall and never crosses another, so there is no bond, no grid and no stone the eye finds twice.
Under each line the stone bulges into the light, hangs in folds, and ends in shade over the next one.
"""
import numpy as np

from pb_kit_cave_matter import noise

# the tones right under a crease and right over one, by how far off it is
CREST = ((0, 1, 2, 3, 5, 9, 18), (-3.6, -2.9, -1.5, 0.3, 1.25, 0.8, 0))
FOOT = ((0, 1, 2, 5, 11), (0.9, -0.2, -1.1, -0.9, 0))


def folds(width, seed, halves=(4, 6, 7, 9, 12, 16)):
    """The folds of one shelf side by side: 1 in the middle of each, 0 where two meet."""
    random = np.random.default_rng(seed)
    out, x = np.zeros(width), 0
    start = int(random.integers(0, width))
    while x < width:
        wide = 2 * int(random.choice(halves))
        wide = width - x if width - x - wide < 8 else wide
        far = (np.arange(wide) + 0.5) / wide * 2 - 1
        out[(start + x + np.arange(wide)) % width] = np.sqrt(1 - np.abs(far) ** 2.2) * random.uniform(0.35, 1)
        x += wide

    return out


def phase(size, count, seed, fold=0.24):
    """How many shelves lie over each pixel, with its part of the next: `count` of them to the sheet."""
    width, height = size
    phi = count * np.arange(height)[:, None] / height + noise(size, (120, 64), seed) * 0.6 + noise(size, (38, 64), seed + 1) * 0.3
    hung = np.stack([folds(width, seed * 100 + i) for i in range(count)])
    shelf = np.floor(phi).astype(int)
    part = phi - shelf
    part = part * part * (3 - 2 * part)
    x = np.arange(width)[None]
    folded = hung[shelf % count, x] * (1 - part) + hung[(shelf + 1) % count, x] * part

    return phi - folded * fold + noise(size, (7, 36), seed + 3) * 0.04


def rows_since(mask):
    """How many rows down from the last marked one, going round where the sheet wraps."""
    out, run = np.zeros(mask.shape, int), np.full(mask.shape[1], 999)
    for y in [*range(len(mask))] * 2:
        run = np.where(mask[y], 0, run + 1)
        out[y] = run

    return out


def flow_field(size, count, seed, spec):
    """The wall's tones, wrapping both ways, and what the rest is drawn by: `down` and `up`, how far a
    pixel is under one crease and over the next, and how `deep` that crease is cut there."""
    width, height = size
    phi = phase(size, count, seed)
    shelf = np.floor(phi).astype(int) % count
    under = shelf != np.roll(shelf, 1, 0)
    down, up = rows_since(under), rows_since(np.roll(under, -1, 0)[::-1])[::-1]
    along = np.clip(0.66 + noise((width, count * 4), (46, 4), seed + 9) * 1.1, 0.06, 1.15)
    cut = lambda number: along[(number % count) * 4, np.arange(width)[None]]

    side = np.clip((np.roll(phi, -2, 1) - np.roll(phi, 2, 1)) * spec.get('fold', 5.5), -1.4, 1.4)
    broad = noise(size, (74, 84), seed + 6)
    swell = np.clip((np.roll(broad, -12, 1) - np.roll(broad, 12, 1)) * spec.get('swell', 1.5), -1.2, 1.2)
    flutes = noise(size, (5, 60), seed + 4) + 0.5 * noise(size, (2.6, 34), seed + 5)
    flutes = (np.roll(flutes, -1, 1) - np.roll(flutes, 1, 1)) * spec.get('flute', 0.9)
    tones = spec['base'] + side + swell + flutes + broad * 0.45 + noise(size, (3, 8), seed + 7) * 0.2
    tones += np.interp(down, *CREST) * cut(shelf) + np.interp(up, *FOOT) * cut(shelf + 1)

    return tones, dict(down=down, up=up, shelf=shelf, deep=cut(shelf))


def hung_drips(tones, field, spots, seed):
    """Small teeth along the creases that are cut deep, pale, over the dark under them."""
    height, width = tones.shape
    random = np.random.default_rng(seed)
    marks = np.argwhere((field['down'] == 0) & (field['deep'] > 0.8))
    for y, x in marks[random.permutation(len(marks))[:spots]]:
        long, half = random.integers(4, 12), random.uniform(0.9, 2.2)
        for row in range(long):
            wide = half * (1 - row / long) ** 0.7
            for far in range(-int(wide + 0.5), int(wide + 0.5) + 1):
                tone = 6.0 - far * 1.1 - row / long * 1.4
                tones[(y - 1 + row) % height, (x + far) % width] = tone
            tones[(y - 1 + row) % height, (x + int(wide + 0.5) + 1) % width] = 1.6

    return tones


def stains(size, field, seed, share=0.8, long=26):
    """Where rust ran down from a crease: thin streaks, each as long as it likes, from 0 to 1."""
    width, height = size
    streak = noise(size, (4, 90), seed) + 0.8 * noise(size, (54, 70), seed + 1)
    reach = long * (0.6 + noise(size, (5, 80), seed + 2) * 0.6)

    return (streak > share) & (field['down'] > 1) & (field['down'] < reach) & (field['deep'] > 0.4)


def torn(size, seed):
    """What to add to a patch of colour so that its edge runs down in streaks, as water leaves it."""
    return noise(size, (3, 46), seed) * 0.5 + noise(size, (9, 80), seed + 1) * 0.5 + noise(size, (2, 14), seed + 2) * 0.22
