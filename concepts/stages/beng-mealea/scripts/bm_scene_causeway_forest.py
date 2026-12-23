"""The grass on the Naga Causeway's far shore, out of the `moat-far` painting, and the morning's greens."""
from functools import cache

import numpy as np
from PIL import Image

from bm_art import snapped, without_specks
from bm_kit_matter import ramp
from bm_light import hue_of
from bm_scene_causeway_temple import light_of, onto_ramp

LEAF = ramp('#3f827b', '#53947c', '#72a777', '#98ba70', '#c0cd7a', '#e5de98')
TRUNK = ramp('#6f9a92', '#a9bfa6', '#e2dfb8', '#f8f0cc')
# the painting's row the shore's grass ends on
GRASS = 143


def seen_above(mask, rows):
    """Whether any of `mask` lies in the same column within so many rows over a pixel."""
    down = np.cumsum(mask, 0)
    before = np.vstack([np.zeros((rows, mask.shape[1]), int), down[:-rows]])

    return down - before > 0


@cache
def pixels_of():
    pixels = np.asarray(snapped('moat-far')).copy()
    light = light_of(pixels)
    hue, _ = hue_of(pixels[..., :3].astype(float))
    out = pixels.copy()
    out[..., :3] = onto_ramp(light, LEAF, 20, 138)
    bark = (hue < 78) & (light > 118)
    out[bark, :3] = onto_ramp(light, TRUNK, 70, 200)[bark]
    out[pixels[..., 3] == 0] = 0

    return out, hue, light


def painted_grass():
    """The painting's near bushes and its grass, without the ruins and the far wood behind them."""
    pixels, hue, light = pixels_of()
    row = np.arange(pixels.shape[0])[:, None] + np.zeros(light.shape)
    leaves = (hue < 165) & (light > 58) & (row > 96)
    far = (hue > 172) & (hue < 250) & ~seen_above(leaves, 40) & (row < 122)
    out = pixels.copy()
    out[far] = 0

    return without_specks(Image.fromarray(out), 14)
