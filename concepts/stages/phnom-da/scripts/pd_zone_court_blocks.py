"""A loose block of laterite or sandstone, pitted, lit from the upper left."""
import numpy as np

from pd_kit_matter import noise


def fallen_stone(tones, box, base, rng):
    """One block in `box`: its top and its left in the sun, its corners knocked off, pitted."""
    left, top, right, foot = box
    wide, tall = right - left, foot - top
    broad = noise((64, 32), (11, 7), rng.randint(0, 99))[:tall, :wide]
    face = base + broad * 0.9 - np.linspace(0, 0.7, wide)[None] - np.linspace(0, 0.8, tall)[:, None]
    for _ in range(wide * tall // 26):
        y, x = rng.randrange(2, tall - 1), rng.randrange(2, wide - 1)
        face[y, x] -= 1.3
        face[y, x - 1] += 0.4

    face[0], face[1] = base + 2.1, base + 1.1
    face[:, 0], face[1:-2, 1] = base + 1.7, base + 0.8
    face[:, -1], face[-1] = base - 2.4, base - 2.0
    face[-2, 2:] -= 0.9
    for y, x in ((0, 0), (0, -1), (-1, 0), (-1, -1), (0, -2), (1, -1)):
        face[y, x] = np.nan
    tones[top:foot, left:right] = face
