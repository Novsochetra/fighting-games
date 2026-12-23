"""The faces of the heap's blocks: three flat planes from the light to the shade, and a crack, a
worn hollow or a patch of lichen on each big one."""
import numpy as np

from bm_kit_cause_relief import UP, faces, rim
from bm_kit_heap_light import patchy

# from one stone's upper left to its lower right
ACROSS, DOWN = 0.62, 0.78


def planes(labels, count, seed):
    """1 where a stone's face is turned to the light, 0 over its middle, -1 where it turns away; each
    stone breaks at its own two lines, and they are never ruled."""
    random = np.random.default_rng(seed)
    across, down = faces(labels, count)
    owner = np.maximum(labels, 0)
    turned = across * ACROSS + down * DOWN + patchy(labels.shape[::-1], (8, 6), seed + 1) * 0.16
    lit, dark = random.uniform(-0.55, -0.12, count)[owner], random.uniform(0.3, 0.72, count)[owner]

    return np.where(turned < lit, 1.0, 0) - np.where(turned > dark, 1.0, 0)


def big_ones(field, least):
    """The stones of more than so many pixels, by name."""
    names, sizes = np.unique(field.labels[field.labels >= 0], return_counts=True)

    return names[sizes >= least]


def crack(out, field, mine, random):
    """From the upper side down across the block, forked once; the lip on its right catches light."""
    height, width = mine.shape
    starts = np.argwhere(mine & (rim(field.labels, UP) == 1))
    y, x = starts[random.integers(len(starts))]
    lean, long = random.uniform(-0.8, 0.8), int(np.sqrt(mine.sum()) * random.uniform(0.5, 0.95))
    fork = random.integers(3, max(4, long))
    ways = [(y, float(x), lean, long), (y + fork, x + lean * fork, -lean + random.choice((-0.6, 0.6)), long // 3)]
    for top, column, slope, steps in ways:
        for step in range(steps):
            row, at = (top + step) % height, round(column) % width
            if not mine[row, at]:
                break

            out[row, at] = 0.4
            if mine[row, (at + 1) % width]:
                out[row, (at + 1) % width] += 0.8

            # never more than a pixel to the side, or a crack is a row of dots
            column += np.clip(slope + random.choice((-0.7, 0, 0, 0.7)), -1, 1)


def pits(out, field, mine, random):
    """A worn hollow, wider than it is deep, light on its lower lip: one to a stone, as two dark spots
    side by side are eyes."""
    height, width = mine.shape
    spots = np.argwhere(mine & (field.deep > 3))
    if not len(spots):
        return

    y, x = spots[random.integers(len(spots))]
    for down, across, tone in ((0, 0, 0.8), (0, 1, 0.8), (0, 2, 1.4), (1, 1, 1.2), (1, 0, 4), (2, 1, 4), (1, 2, 4)):
        row, column = (y + down) % height, (x + across) % width
        if mine[row, column]:
            out[row, column] = tone


def lichen(out, field, mine, random):
    """A pale crust with an uneven rim, on the face or over a corner."""
    height, width = mine.shape
    spots = np.argwhere(mine & (field.deep > 2))
    y, x = spots[random.integers(len(spots))]
    across = (np.arange(width) - x + width / 2) % width - width / 2
    down = (np.arange(height) - y + height / 2) % height - height / 2
    far = np.hypot(across[None] / random.uniform(2.4, 4), down[:, None] / random.uniform(1.7, 2.6))
    crust = mine & (far + patchy((width, height), (2.5, 2), int(random.integers(999))) * 0.5 < 1)
    out[crust & (field.deep > 1)] += 1


MARKS = (crack, lichen, pits, crack, pits)


def weathered(tones, field, least, seed):
    """One mark on every big stone, so no large face is empty and none is busy; the great and the
    carved ones have their own."""
    random = np.random.default_rng(seed)
    out = tones.copy()
    for name in big_ones(field, least):
        if field.kinds[name] == 'great':
            crack(out, field, field.labels == name, random)
        elif field.kinds[name] in ('big', ''):
            MARKS[random.integers(len(MARKS))](out, field, field.labels == name, random)

    return out


def no_brighter(tones, field, most):
    """The brightest silver is the walk line's alone: `most` is the lightest tone of each kind."""
    limit = np.array([most.get(kind, 5) for kind in field.kinds])[np.maximum(field.labels, 0)]

    return np.where(field.labels >= 0, np.minimum(tones, limit), tones)


def silvered(tones, field, share, least, seed, light=5):
    """One big block in so many has a broad edge to the last of the sky, wide enough to see at once."""
    names = big_ones(field, least)
    chosen = np.random.default_rng(seed).permutation(names)[:round(len(names) * share)]
    broad = np.isin(field.labels, chosen) & (field.lit > 0.45) & (field.deep < 4) & (field.deep > 1)
    worn = patchy(field.size, (4, 3), seed) < 0.35

    return np.where(broad & worn, np.maximum(tones, light), tones)


def pocketed(tones, field, spec, seed):
    """The wall in deep and shallow: a stone whose middle lies in a pocket is as many tones darker, and
    its lit rim with it, so the eye is led from light to light and rests between."""
    patch = patchy(field.size, spec['apart'], seed)
    deep = np.zeros(max(1, field.count))
    for name in range(field.count):
        mine = field.labels == name
        if mine.any() and field.kinds[name] not in spec['never']:
            deep[name] = patch[mine].mean()

    steps = np.select([deep > spec['from'][1], deep > spec['from'][0]], spec['steps'][::-1], 0)[np.maximum(field.labels, 0)]

    return np.where(field.labels >= 0, np.maximum(tones - steps, np.minimum(tones, 0.6)), tones)
