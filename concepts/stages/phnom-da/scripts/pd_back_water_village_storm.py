"""The storm over the Stilt Village, darker than where the canal ends and lighter than over the Cut: a
shade laid on its sky, deepest aloft, and its far layers taken down with it, all but their lamps."""
import numpy as np

from pd_back_water_kit import picture_of, pixels_of
from pd_fx_tools import veil, wavy

HEIGHT = 216
SHADE = (30, 38, 50)
DUSK = np.array((0.8, 0.83, 0.87))


def gloom(width=460):
    """Under it the pale break over the hill stays open, so that the tower and the fighters stand clear."""
    rows = np.arange(HEIGHT)
    share = np.interp(rows, [0, 34, 62, 100, 128, 216], [1, 0.84, 0.5, 0.32, 0.3, 0.3])[:, None]
    uneven = 0.1 * wavy((HEIGHT, width), 150, 20, 451) * np.clip(1 - rows / 110, 0, 1)[:, None]

    return veil(np.clip(share + uneven, 0, 1) * np.ones((1, width)), SHADE, levels=24, peak=0.5)


def stormed(layer, share=1.0):
    """A finished layer in this light: everything a step down toward slate but what a lamp lights."""
    pixels = pixels_of(layer).astype(float)
    rgb = pixels[..., :3]
    warm = np.clip((rgb[..., 0] - rgb[..., 2] - 60) / 40, 0, 1)[..., None]
    pixels[..., :3] = rgb * (1 - (1 - DUSK) * share * (1 - warm))

    return picture_of(pixels.round())
