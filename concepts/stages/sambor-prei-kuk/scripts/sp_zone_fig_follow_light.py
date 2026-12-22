"""The day that comes down after the hero as he falls from the Fig Ruin, laid on the shaft's own wall
(`fall-shaft.png`, for `sp_ride_fall.py`): dusty and pale behind the way he goes, or a dark hero is lost on dark
brick halfway down. It goes up in small whole steps whose edges wander, with no dither in it.
"""
import numpy as np
from PIL import Image
from scipy import ndimage

from sp_dress_kit import dice

# his way across the wall: he leaves near its middle and lands at its left, so its column for a row of the shaft
START, SLOPE = 204, -0.262
HALF = 58
# it takes over from the painted beam under the hole, and is gone where the Dig's own wells begin
ROWS = (60, 150, 500, 590)
STEPS = 7
DUST = np.array((90, 80, 56), float)
GAIN, HAZE = 0.3, 0.38
# what is already pale takes none of it, or the wall's highlights fold into its lamps' colours
DARK, PALE = 70, 150


def wander(rng, size, wide):
    field = ndimage.gaussian_filter(rng.standard_normal(size), wide)

    return field / field.std()


def follow_light(image):
    values = np.asarray(image.convert('RGBA')).copy()
    size = values.shape[:2]
    y, x = np.mgrid[0:size[0], 0:size[1]].astype(float)
    rng = dice('fig-follow-light')
    across = np.abs(x - START - SLOPE * y) / (HALF * (1 + 0.16 * wander(rng, size, (16, 9))))
    along = np.interp(y, ROWS, (0, 1, 1, 0))
    share = np.clip(1 - across ** 1.6, 0, 1) * along + 0.05 * wander(rng, size, 1.6)
    share = np.clip(np.floor(share * STEPS) / STEPS, 0, 1)[..., None]

    paint = values[..., :3].astype(float)
    light = paint.mean(axis=2, keepdims=True)
    takes = np.clip(light / DARK, 0.35, 1) * np.clip((PALE - light) / 40, 0, 1) * share
    values[..., :3] = np.clip(np.rint(paint * (1 + GAIN * takes) + DUST * HAZE * takes), 0, 255)

    return Image.fromarray(values, 'RGBA')
