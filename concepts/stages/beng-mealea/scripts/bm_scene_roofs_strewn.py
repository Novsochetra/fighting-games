"""What has come down off the gate and lies before its feet: broken stones and dry grass along the ridge, so the
gate stands behind the road and not on it. It is part of the ridge that gives way, and goes down with it."""
import numpy as np
from PIL import Image

from bm_kit_matter import ramp
from bm_scene_roofs_courses import COLD

# the rows over the walk line it needs, which is the row the fall's carrier stands him on (beng-mealea-fall.js)
OVER = 9
LINE = (28, 52, 74)
LIT = ramp('#5f5140', '#8d6a41', '#b98a4a', '#dcaa54', '#f2cb70', '#ffe9ab')
DRY = ramp('#6e5a34', '#a07f3c', '#cda347', '#ecc866')
# [left, how wide, how tall, how much of its left corner is off]
WEST_AND_ON = ((1, 9, 5, 2), (9, 6, 3, 1), (20, 12, 7, 3), (31, 5, 3, 1), (44, 7, 4, 2), (60, 10, 6, 1), (69, 6, 3, 2))
# [foot, height, how far its tip leans]
BLADES = (
    (17, 6, -2), (18, 8, 0), (19, 5, 2), (36, 4, -1), (37, 6, 1), (52, 7, -2), (53, 9, 1), (54, 6, 2), (55, 4, 3), (58, 5, -1), (77, 7, 0), (78, 5, 2),
)


def lying(out, left, wide, tall, off, foot):
    """One stone: the sun on its top and its left, its right end in the ridge's own blue."""
    y, x = np.mgrid[0:tall, 0:wide]
    there = (x + y >= off) & ((wide - 1 - x) + y >= off // 2)
    tone = 3.6 - x / wide * 2.2 - (y > tall * 0.6) * 0.8
    tone = np.where(y <= np.maximum(off - x, 0), 5, tone)
    colours = LIT[np.clip(tone.round(), 0, 5).astype(int)]
    colours[(x > wide * 0.74) & (y > 0)] = COLD[2]
    edge = there & ((x == wide - 1) | (y == tall - 1))
    colours[edge] = LINE
    spot = out[foot - tall:foot, left:left + wide]
    spot[there, :3], spot[there, 3] = colours[there], 255


def strewn(picture):
    """The ridge's picture with it on top."""
    ridge = np.asarray(picture)
    out = np.zeros((ridge.shape[0] + OVER, ridge.shape[1], 4), np.uint8)
    out[OVER:] = ridge
    for foot, tall, lean in BLADES:
        for up in range(tall):
            column = foot + round(lean * (up / tall) ** 1.6)
            if 0 <= column < out.shape[1]:
                out[OVER - 1 - up, column] = (*DRY[min(3, 4 * up // tall)], 255)

    for left, wide, tall, off in WEST_AND_ON:
        lying(out, left, wide, tall, off, OVER)

    return Image.fromarray(out)
