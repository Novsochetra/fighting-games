"""The root hall's great fig, `dress/cz-rootwall`: rework/d-roots-lit as it was painted, its trunk gone on up past
the screen's top, its kerb on the bed of the lotus basin. One hard shaft of day falls across it from the upper
left and ends on the lotus (its rays: np_zone_conduit_day.py); all the rest of it stands in the drain's shade.
"""
import numpy as np
from PIL import Image

from np_settle import settled
from np_water_join import met
from np_zone_conduit_cells import art, few

WIDE, COLOURS = 160, 48
# the trunk and the torn vault are cut level on the painting's row HEAD: the rows under it once more over
# them, MORE of them, met along the bark's own lines
HEAD, MORE, JOINT = 7, 14, 5
# what the drain's air makes of the painter's shade and of what he set in the sun, which is all that is warm; in
# the sun what is lighter than KNEE keeps so much of its light over it, so that the bark is bright and never bleached
SHADE, SUN = np.array((0.84, 0.92, 0.92)), np.array((1.02, 1.04, 0.94))
KNEE, OVER = 150, 0.6

# the falls' mist over the basin, behind who stands in it, as he is as dark as the roots are: the rows over the
# water it lies on, thicker in three flat steps the nearer the water, its colour the light hall's beside it. It
# drifts, so no step ends level, and it is thin where the day falls, which is bright enough
WATER, MIST = 69, np.array((104, 146, 134))
MIST_FROM, MIST_SHARES = (50, 33, 17), (0.15, 0.15, 0.14)


def taller(pixels):
    """The painted roots with more of their trunk over them."""
    body = pixels[HEAD:]
    more = body[1:1 + MORE]

    return np.concatenate([more[:-JOINT], met(more[-JOINT:], body[:JOINT]), body[JOINT:]])


def calmed(pixels):
    values = pixels[..., :3].astype(float)
    values *= np.where((values[..., 0] > values[..., 2] * 1.08)[..., None], SUN, SHADE)
    light = values @ (0.3, 0.59, 0.11)
    held = np.where(light > KNEE, (KNEE + (light - KNEE) * OVER) / np.maximum(light, 1), 1)
    out = pixels.copy()
    out[..., :3] = (values * held[..., None]).round()

    return out


def misted(pixels):
    foot = np.flatnonzero(pixels[..., 3].any(1))[-1] + 1
    over = (foot - WATER) - np.arange(pixels.shape[0])[:, None]
    along = np.arange(pixels.shape[1])[None]
    share = np.zeros(pixels.shape[:2])
    for i, (tall, more) in enumerate(zip(MIST_FROM, MIST_SHARES)):
        drift = 4 * np.sin(along * 0.052 + i * 2.1) + 2.4 * np.sin(along * 0.137 + i)
        share += more * ((over > -3) & (over < tall + np.round(drift)))

    values = pixels[..., :3].astype(float)
    sunlit = values[..., 0] > values[..., 2] * 1.08
    share = np.where(sunlit, share * 0.3, share)[..., None]
    out = pixels.copy()
    out[..., :3] = (values + (MIST - values) * share).round()

    return out


def rootwall():
    lit = few(misted(calmed(taller(art('d-roots-lit', WIDE, COLOURS)))), COLOURS + 24)

    return settled(Image.fromarray(lit[:np.flatnonzero(lit[..., 3].any(1))[-1] + 1]))


def build():
    return {'cz-rootwall': rootwall()}
