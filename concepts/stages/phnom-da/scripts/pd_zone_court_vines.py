"""Three creepers of their own shapes hung over the causeway's kerb, their tips stirred by the wind."""
import random

import numpy as np
from PIL import Image

from pd_kit_court import MOSS
from pd_kit_matter import paint

FRAMES = 4


def vine(length, kinks, seed, frame):
    """A creeper hung over the lip: one stem with leaves in pairs, its tip stirred by the wind."""
    rng = random.Random(seed)
    out = np.full((length + 2, 9), np.nan)
    stir = (0, 1, 1, 0)[frame]
    for y in range(length):
        share = y / length
        x = 4 + round(kinks * np.sin(y * 0.33 + seed)) + round(stir * share ** 2)
        out[y, x] = 1.4 + (1 - share)
        if y % 3 == rng.randint(0, 2) and y > 1:
            side = 1 if (y // 3) % 2 else -1
            out[y, x + side] = 3.6 - share
            out[y + 1, x + side] = 2.4
    out[0, 3:6] = 3.0

    return Image.fromarray(paint(out, MOSS))


def vines():
    shapes = {'court-vine-a': (30, 1, 2), 'court-vine-b': (19, 2, 7), 'court-vine-c': (11, 1, 4)}

    return {f'{name}-{frame}': vine(*spec, frame) for name, spec in shapes.items() for frame in range(FRAMES)}
