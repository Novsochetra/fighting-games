"""How the heap comes to lie: great blocks thrown on each other first, then whatever still fits between
them, down to gravel."""
import numpy as np

from bm_kit_rubble_blocks import outside, window


def strewn(size, sort, seed, lap, under=()):
    """Great blocks thrown on a heap: each comes to lie where it laps over the others, or over those
    `under` which it will lie, by about the share `lap`, so they lean on each other. A sort is (how
    many, half widths, half heights, leans)."""
    random = np.random.default_rng(seed)
    count, wides, talls, leans = sort
    taken, blocks = covered(size, under), []
    for wide in random.permutation(np.linspace(*wides, count)):
        tall, lean = random.uniform(*talls), random.choice(leans) * random.choice((-1, 1))
        spots = random.uniform((0, 0), size, (70, 2))
        tries = [(x, y, wide, tall, lean) for x, y in spots]
        laps = np.array([abs(lapped(block, taken, size) - lap) for block in tries])
        # rather where the heap is still thin, so no stretch of it is all gravel
        thick = np.array([crowded(block, taken, size) for block in tries])
        best = int(np.argmin(laps + thick * 0.4 + (laps > 0.12)))
        if laps[best] <= 0.12:
            blocks.append(tries[best])
            taken |= covered(size, blocks[-1:], 0)

    return blocks


def lapped(block, taken, size):
    """The share of a block that lies over what is taken, from every other pixel of it."""
    x, y, _ = window(block, size, 1)
    x, y = x[::2, ::2], y[::2, ::2]
    mine = outside(block, x + 0.5, y + 0.5) < 0

    return (mine & taken[y % size[1], x % size[0]]).sum() / mine.sum()


def crowded(block, taken, size, reach=44):
    """The share of the wall round a block's middle that is taken."""
    x, y = (np.arange(int(middle) - reach, int(middle) + reach, 4) for middle in block[:2])

    return taken[np.ix_(y % size[1], x % size[0])].mean()


def covered(size, blocks, less=2.0):
    """Where blocks lie, but for their outer pixels, so that others can be pushed in under their edges."""
    taken = np.zeros((size[1], size[0]), bool)
    for block in blocks:
        x, y, into = window(block, size, 1)
        taken[into] |= outside(block, x + 0.5, y + 0.5) < -less

    return taken


def packed(size, sorts, seed, taken=None):
    """Blocks thrown in, the greatest first, each where it hardly laps over what lies there already.
    A sort is (tries, half widths, half heights, leans)."""
    random = np.random.default_rng(seed)
    taken = np.zeros((size[1], size[0]), bool) if taken is None else taken.copy()
    blocks = []
    for tries, wides, talls, leans in sorts:
        for _ in range(tries):
            spot = random.uniform(0, size[0]), random.uniform(0, size[1])
            if taken[int(spot[1]), int(spot[0])]:
                continue

            wide, tall = random.uniform(*wides), random.uniform(*talls)
            block = (*spot, wide, tall, random.choice(leans) * random.choice((-1, 1)))
            x, y, into = window(block, size, 1)
            mine = outside(block, x + 0.5, y + 0.5) < -0.3
            if (mine & taken[into]).sum() <= mine.sum() * (0.05 if block[2] > 3.4 else 0.15):
                taken[into] |= mine
                blocks.append(block)

    return blocks
