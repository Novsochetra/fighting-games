"""The stones of whatever wall stands behind the road: the kit's own way of laying and wearing them, but in low
courses of small ones. The ground before it is of blocks twice as great, so the eye tells the two apart before it
sees a colour; and the haze of the gallery's air on them (`aired`), so none of their joints is as dark as a line of
the ground."""
from functools import lru_cache

import numpy as np

from bm_kit_matter import calmed
from bm_kit_pass_bond import bond
from bm_kit_pass_faces import tones_of
from bm_kit_pass_wear import corners_off
from bm_props_matter import Drawing

SIZE = 1696, 256
COURSES = (11, 9, 13, 10, 12, 8, 14, 11, 9, 13, 10, 12, 9, 14, 11, 10, 13, 9, 12, 10, 14, 12, 10)
LAID = dict(wides=(11, 33), split=0.08, deep=0.1, slipped=0.05)
KINDS = (0.62, 0.08, 0.12, 0.08, 0.04, 0.06)
FACE = dict(base=2.8, own=0.3, damp=0.5, patch=0.5, light=0.9, low=0.5, joint=1.0, tight=0.5, kinds=KINDS)
SEED = 27
HAZE = np.array([0x8f, 0xb6, 0xc6], float)
# how far the darkest and the palest step of a ramp go over to the haze
MOST, LEAST = 0.36, 0.12


@lru_cache(maxsize=1)
def tones():
    assert sum(COURSES) == SIZE[1]
    labels = corners_off(bond(SIZE, COURSES, LAID, SEED), 0.05, SEED + 1)

    return calmed(tones_of(labels, FACE, SEED + 2))


def small_stones(base=0.42, bite=1.0):
    even = tones() / np.median(tones())

    return Drawing(np.clip(base * even ** bite, 0, 1), np.full(even.shape, 'slate', dtype='U12'))


def aired(ramp, much=1.0):
    """A ramp as it is seen through the air of the gallery."""
    share = np.linspace(MOST, LEAST, len(ramp))[:, None] * much

    return (ramp * (1 - share) + HAZE * share).round()


def aired_inks(inks, much=1.0):
    return {name: aired(ramp, much) for name, ramp in inks.items()}


def aired_picture(pixels, much=1.0):
    """The same air over a picture that is painted already, whatever its inks: the darker, the more of it."""
    out = pixels.astype(float)
    light = (out[..., :3] @ (0.3, 0.59, 0.11) / 235)[..., None].clip(0, 1)
    share = (MOST + 0.1 + (LEAST - MOST - 0.1) * light) * much
    out[..., :3] = np.where(out[..., 3:] > 0, out[..., :3] * (1 - share) + HAZE * share, 0)

    return out.round().astype(np.uint8)
