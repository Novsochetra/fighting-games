"""The low sun that lies warm on the floor of the Fig Ruin's wood, between the leaning pier and the diggers' camp:
the far trunks' feet, the mist between them and the leaves under them go from lime to gold, in small steps from
where it begins down to the ground, and from the middle of the glade out to its sides. Its upper edge is
ragged, never a level one."""
import numpy as np

from sp_layers_east import numbers, picture

STEPS = 12
# what gold light leaves of the wood's own lime, and what it adds where the wood is already bright
KEEPS, ADDS = np.array((1.04, 0.9, 0.68)), np.array((12, 1, -4))


def ragged(wide, seed):
    """how many rows higher or lower it begins on each column: slow swells, and the odd tuft a few columns wide"""
    rng = np.random.default_rng(seed)
    across = np.arange(wide)
    swells = 9 * np.sin(across / 23 + seed) + 6 * np.sin(across / 9.5 + 2 * seed)
    tufts = np.repeat(rng.integers(-7, 8, wide // 2 + 1), 2)[:wide]

    return swells + np.convolve(tufts, (0.25, 0.5, 0.25), 'same')


def low_gold(image, middle, half, rows):
    """`rows` are where it begins and where it is whole; it holds from there to the strip's foot"""
    values = numbers(image)
    high, wide = values.shape[:2]
    down = np.arange(high)[:, None] + ragged(wide, middle)[None]
    down = np.clip((down - rows[0]) / (rows[1] - rows[0]), 0, 1)

    across = np.clip(1.5 * (1 - np.abs(np.arange(wide) - middle) / half), 0, 1)
    share = np.round(down * across * STEPS)[..., None] / STEPS
    # old brick is warm already, and more gold would turn it mustard
    share = share * np.clip(1 - (values[..., :1] - values[..., 1:2] - 6) / 24, 0.2, 1)
    bright = np.clip((values[..., :3].mean(-1, keepdims=True) - 90) / 110, 0, 1)
    gold = values[..., :3] * KEEPS + ADDS * bright
    values[..., :3] = np.clip(values[..., :3] * (1 - share) + gold * share, 0, 255)

    return picture(values)
