"""What hangs in lines from a kit's undersides: dry grass and weed in loose locks, roots, leafy creepers,
ferns in the joints. Every one starts on something solid."""
import numpy as np

from bc_kit_hang import foot_of
from bc_kit_plants import creeper, fern


def locks(solid, spec, seed):
    """Loose locks of dry grass or weed that lie over the stones and hang past them: `count` of them, each
    `blades` strands `long`, starting `from` rows down; bright where they bend over, dark at the tips."""
    height, width = solid.shape
    random = np.random.default_rng(seed)
    foot = foot_of(solid)
    out = np.full((height, width), np.nan)
    for i in range(spec['count']):
        middle, start = (i + random.uniform(0.1, 0.9)) * width / spec['count'], random.uniform(*spec['from'])
        count, most = int(random.integers(*spec['blades'])), random.uniform(*spec['long'])
        for one in range(count):
            side = (one / max(1, count - 1) - 0.5) * 2
            x, long = middle + side * count * 0.55, most * (1 - 0.45 * abs(side)) * random.uniform(0.7, 1.1)
            tone, sway = spec['tone'] - (one % 2) * 1.3, random.uniform(0, 6)
            for step in range(int(long)):
                y = round(start + abs(side) * 2 + step)
                column = round(x + side * 1.4 * (step / long) ** 0.5 + 0.7 * np.sin(step * 0.27 + sway)) % width
                if y < min(height, max(foot[column], 6) + spec['past']):
                    out[y, column] = tone - (step / long) ** 1.2 * spec['fades']

    return out


def leafy(shape, spec, seed):
    """Creepers with leaves by turns, at (column, how long) each."""
    random = np.random.default_rng(seed)
    out = np.full(shape, np.nan)
    for x, long in spec['at']:
        creeper(out, x, long, random, int(random.integers(0, 4)), spec['tone'])

    return out


def ferns(shape, spec, seed):
    """Ferns rooted in the joints, at (column, row, size) each."""
    random = np.random.default_rng(seed)
    out = np.full(shape, np.nan)
    for x, y, size in spec:
        fern(out, (x, y), size, random)

    return out
