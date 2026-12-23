"""Laterite, the iron-red stone the bank was built of: a sponge gone hard, so it is pitted all over,
its edges are bitten and no bevel on it runs unbroken. Some of it still lies in the courses it was
laid in, the rest is lumps in the earth."""
import numpy as np

from bm_kit_heap_light import shaded
from bm_kit_heap_pack import fill_with
from bm_kit_heap_shapes import block, lump

# pits that lie together: (down, across) of each, in a slanting run or one over the other. Two of them
# level with each other over a third would be a face
CLUSTERS = (((0, 0), (1, 1)), ((0, 0), (2, 1), (4, 1)), ((0, 1), (2, 0)), ((0, 0), (1, 1), (3, 2)), ((0, 0), (0, 1)), ((0, 0),))
# how much darker a pit is than its stone, and how much lighter its lower lip
PIT, LIP = 1.6, 0.8


def laterite(wide, tall, angle, random):
    """What is left of a cut block, or a lump that never was one."""
    if random.random() < 0.3:
        return block(wide, tall, angle * 0.7, random, 4)

    return lump(wide, tall, angle, random, 3.0, 0.16)


def coursed(field, runs, seed):
    """Stretches of the old wall, blocks side by side as a mason set them, sagging in the middle.
    `runs` are (first column, row, how many blocks, how far it sags); a second course lies on some."""
    random = np.random.default_rng(seed)
    for left, row, count, sag in runs:
        tall, start = random.uniform(9.5, 12.5), left
        for i in range(count):
            wide = random.uniform(13, 23) * (0.7 if i in (0, count - 1) else 1)
            share = (i + 0.5) / count * 2 - 1
            down = sag * (1 - share ** 2) + random.uniform(-0.8, 0.8)
            stone = block(wide, tall + random.uniform(-1.2, 1.2), -share * sag * 1.6 + random.uniform(-2, 2), random, 2.6)
            field.put(stone, (round(row + down), round(start + wide / 2)), 'cut')
            start += wide + 0.8

    return field


def bitten(field, share, seed):
    """A pixel gone here and there along every edge."""
    rim = (field.labels >= 0) & (field.deep < 1.1)
    field.labels[rim & (np.random.default_rng(seed).random(rim.shape) < share)] = -1

    return field


def pitted(tones, field, least, apart, seed):
    """A few pits together on every stone of `least` pixels, one more lot for each `apart` it has beyond
    that and at another height; each darker than its stone, with the light on its lower lip."""
    random = np.random.default_rng(seed)
    out = tones.copy()
    height, width = tones.shape
    inside = (field.labels >= 0) & (field.deep > 2.2)
    names, sizes = np.unique(field.labels[field.labels >= 0], return_counts=True)
    for name, size in zip(names, sizes):
        spots = np.argwhere(inside & (field.labels == name)) if size >= least else ()
        if not len(spots):
            continue

        taken = []
        for _ in range(1 + int((size - least) // apart)):
            clear = [spot for spot in spots if all(abs(spot[0] - row) > 3 for row in taken)]
            if not clear:
                break

            y, x = clear[random.integers(len(clear))]
            taken.append(y)
            for down, across in CLUSTERS[random.integers(len(CLUSTERS))]:
                row, column = (y + down) % height, (x + across) % width
                if inside[row, column] and field.labels[row, column] == name:
                    out[row, column] -= PIT
                    # deep in the shade nothing has a lit lip
                    out[(row + 1) % height, column] += LIP * (tones[row, column] > 2.2)

    return out


def packed(field, kinds, seed, **where):
    random = np.random.default_rng(seed)
    for i, (kind, count, wides, talls, shapes, apart) in enumerate(kinds):
        made = [laterite(random.uniform(*wides), random.uniform(*talls), random.normal(0, 14), random) for _ in range(shapes)]
        fill_with(field, made, count, seed + i, apart, kind, **where)

    return field


def stone_tones(field, spec, seed):
    return pitted(shaded(field, spec, seed), field, 70, 130, seed + 7)
