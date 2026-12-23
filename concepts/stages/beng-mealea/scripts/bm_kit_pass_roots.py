"""Roots that found a joint and hang from it, wet in the passages and dry under the roofs."""
import numpy as np

from bm_kit_pass_hung import RIM


def strand(out, start, long, thick, random):
    """One strand of a root, from its own row down: it wanders in slow bends, thins to a thread and is
    lit along its left side. Gives back where it was halfway, for the next one to leave it there."""
    x, row = start
    height, width = out.shape
    bend, turn, fork = random.uniform(1.1, 2.6), random.uniform(0, 6), start
    drift = random.uniform(-0.16, 0.16)
    for i in range(min(long, height - row)):
        at = round(x + drift * i + bend * (np.sin(turn + i / 3.4) - np.sin(turn)) * min(1, i / 5))
        wide = max(1, round(thick * (1 - 0.8 * i / long)))
        tones = np.linspace(3.4, 1.6, wide) if wide > 1 else np.array([2.7])
        out[row + i, (at + np.arange(wide)) % width] = tones - 0.9 * i / long
        if i == long // 2:
            fork = at, row + i

    return fork


def roots(size, places, seed):
    """`places` are (x, how long, how thick): a thick one parts in two, and has a thread beside it."""
    width, height = size
    random = np.random.default_rng(seed)
    out = np.full((height, width), np.nan)
    for x, long, thick in places:
        if thick > 1:
            strand(out, (x + int(random.choice((-4, 5))), RIM), round(long * 0.55), 1, random)

        fork = strand(out, (x, RIM), long, thick + 0.6, random)
        if thick > 2:
            strand(out, fork, round(long * 0.5), 1, random)

    return out
