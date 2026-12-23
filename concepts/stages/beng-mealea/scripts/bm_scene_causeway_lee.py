"""The still water in the lee of the camp's bay and of the ferry's stage, seen between what they stand on: dark right
under the stone and the boards, with a few level lines of day in it where it comes out on the lake's side."""
import numpy as np
from PIL import Image

from bm_kit_matter import noise, ramp
from bm_scene_causeway_growth import COLUMN

INKS = ramp('#17484f', '#22595f', '#316563', '#4a9290', '#7fb9ae')
# from and to, and the first row of it, under the bay's slabs, then under the stage; its last is under the moat's own
# line there (LOW in bm_scene_causeway_held.py)
LEE, FOOT = ((826, 934, 199), (934, 1156, 191)), 206


def in_the_lee(road):
    """The road's picture with that water laid in behind it."""
    pixels = np.asarray(road).copy()
    clear = pixels[..., 3] == 0
    wide = pixels.shape[1]
    grain, long = noise((wide, 64), (17, 1.5), 33), noise((wide, 64), (41, 2), 34)
    for left, right, top in LEE:
        for row in range(top, FOOT):
            x = COLUMN(left) + np.flatnonzero(clear[row, COLUMN(left):COLUMN(right)])
            tone = np.interp(row, (190, FOOT), (0.6, 2.2)) + long[row % 64, x] * 0.7
            tone = np.where(grain[row % 64, x] > 0.68, tone + 1.5, tone)
            pixels[row, x, :3], pixels[row, x, 3] = INKS[np.clip(tone.round(), 0, 4).astype(int)], 255

    return Image.fromarray(pixels)
