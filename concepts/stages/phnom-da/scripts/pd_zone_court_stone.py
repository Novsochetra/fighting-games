"""What the court's drawn stone pieces share: an empty field of tones, a worn face, one dressed
block, and the moss that creeps down from a ledge. In the court kit's own ramps."""
import random

import numpy as np

from pd_kit_matter import calmed, noise, ramp

SHADE = ramp('#33272c', '#453338', '#5f4a44')


def blank(width, height):
    return np.full((height, width), np.nan)


def stone_face(tones, rng, rough=0.32):
    """Worn sandstone: every pixel a little off its tone, so no edge is ruled."""
    worn = np.array([[rng.gauss(0, rough) for _ in range(tones.shape[1])] for _ in range(tones.shape[0])])

    return calmed(tones + np.where(worn > 0, worn * 0.6, worn))


def stone(tones, box, base, rng):
    """One dressed block: its top and left in the light, a groove of shade under and beside it."""
    left, top, right, foot = box
    tall, wide = foot - top, right - left
    face = base + np.array([[rng.gauss(0, 0.3) for _ in range(wide)] for _ in range(tall)])
    face[0] = base + 1.3
    face[1:, 0] = base + 0.9
    face[1:, -1] = base - 1.7
    face[-1] = base - 1.9
    tones[top:foot, left:right] = face


def mossed(tones, seed, share=0.42, deep=12):
    """Moss that starts on a ledge and creeps down, thick on top, down to single strands."""
    height, width = tones.shape
    rng = random.Random(seed)
    thick = noise((64, 48), (9, 9), seed)[0][:width]
    out = np.full_like(tones, np.nan)
    for x in np.flatnonzero(thick > share):
        strand = 2 + (thick[x] - share) * deep * 1.6 + rng.choice((-2, -1, 0, 0, 1, 3))
        for y in range(min(height, max(1, round(strand)))):
            if np.isnan(tones[y, x]) or (y > strand * 0.6 and rng.random() < 0.3):
                continue
            out[y, x] = 3.7 - y / max(strand, 1) * 2.4 + rng.uniform(-0.5, 0.5)

    return out
