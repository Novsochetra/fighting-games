"""What makes one stretch of a wall unlike the next: a few stones of another colour, straw and chips."""
import numpy as np

from bm_kit_matter import paint


def flecks(size, spec, seed):
    """Small strokes strewn over a field and wrapped round it: straw, roots, chips."""
    width, height = size
    random = np.random.default_rng(seed)
    out = np.full((height, width), np.nan)
    for _ in range(spec['count']):
        x, y = random.uniform(0, width), random.uniform(0, height)
        slope = random.uniform(-spec['slope'], spec['slope'])
        tone = random.choice(spec['tones'])
        for step in range(int(random.integers(*spec['long']))):
            steep = abs(slope) > 1
            across, down = (step / slope, step) if steep else (step, step * slope)
            out[round(y + down) % height, round(x + across) % width] = tone

    return out


def apart(field, share, seed):
    """A share of the stones, no two of them side by side."""
    stone, count = field['stone'], field['count']
    beside = np.eye(count, dtype=bool)
    for axis in (0, 1):
        other = np.roll(stone, 1, axis)
        beside[stone, other] = beside[other, stone] = True

    chosen = np.zeros(count, bool)
    for one in np.random.default_rng(seed).permutation(count):
        if chosen.sum() < share * count and not (beside[one] & chosen).any():
            chosen[one] = True

    return chosen


def recoloured(picture, field, colours, tones, share, seed):
    """A few of the stones in another ramp: an ochre one, a paler one."""
    out, other = picture.copy(), paint(tones, colours)
    mine = apart(field, share, seed)[field['stone']]
    out[mine] = other[mine]

    return out
