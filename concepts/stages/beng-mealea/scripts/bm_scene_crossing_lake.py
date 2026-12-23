"""The water the raft lies on, and its near swell (bm_scene_crossing_landing.py takes both in under the two
landings)."""
import numpy as np
from PIL import Image

from bm_kit_matter import calmed, noise
from bm_scene_crossing_parts import strokes
from bm_scene_crossing_water import broken, painted

LAKE = (512, 48)
SWELL = (448, 20)


def lake():
    """It goes on round its own sides. Its first rows are torn, so the water behind runs into it."""
    wide, tall = LAKE
    rows = np.arange(tall)[:, None]
    still = np.interp(rows, (0, 8, 20, 48), (3.0, 2.5, 1.9, 1.2))
    swell = noise(LAKE, (64, 5), 12) * 0.5 + noise(LAKE, (26, 3), 13) * 0.3
    tones = calmed(broken(still + swell, wide - 40, 41, top=0, long=(10, 34), gap=(140, 420)))
    torn = noise((wide, tall), (30, 1.6), 14) * 0.5 + 0.5 < (rows + 0.5) / 5

    return painted(tones, torn)


def swell():
    """The near water, seen through: whole at its foot and thinning out to its line."""
    wide, tall = SWELL
    rows = np.arange(tall)[:, None]
    tones = 1.5 + noise(SWELL, (56, 4), 21) * 0.8 + noise(SWELL, (22, 3), 22) * 0.4 - rows * 0.02
    for row, start, end in strokes(wide - 30, (2, tall), 23, long=(8, 26), gap=(70, 260)):
        tones[row, max(0, start):max(0, end)] += 1.3

    pixels = np.asarray(painted(calmed(tones))).copy()
    # it comes in from nothing, in torn level streaks, or its first row would rule a line over the lake
    cover = np.array([30, 70, 110, 150, 185])[np.clip(rows[:, 0] // 4, 0, 4)]
    torn = noise(SWELL, (34, 1.6), 24) * 0.5 + 0.5 < (rows + 1.5) / 7
    pixels[..., 3] = cover[:, None] * torn

    return Image.fromarray(pixels)
