"""The light of the Gallery Roofs on black: where the low sun lies along a ridge."""
import numpy as np
from PIL import Image

from bm_art import dithered

SUN = (190, 128, 48)


def ridge_light(wide=150):
    """The sun along a walk line: a thin warm wash that lies on its stones and fades off to the right."""
    tall = 14
    y, x = np.mgrid[0:tall, 0:wide]
    along = np.clip(np.minimum(x / 26, (wide - x) / 90), 0, 1)
    down = np.clip(1 - np.abs(y - 5) / 8, 0, 1)
    out = dithered(along * down) * 0.6
    rgb = np.asarray(SUN, float)[None, None] * out[..., None]

    return Image.fromarray(np.dstack([rgb, np.where(out > 0, 255, 0)]).round().astype(np.uint8))
