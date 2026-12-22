"""The dike's own clay as the engine lays it: the kit's fill in the world's own pixels, with the shade it
takes with depth. A piece laid over a dike with this for its body goes on into it without a seam."""
import numpy as np
from PIL import Image

from pd_art import BACKDROPS

SHADE, DEPTH_MAX = np.array((36, 30, 26), float), 0.34
RAMP_FROM, RAMP_TO = 24, 72


def dike(spot, size, walk):
    """`size` of the fill from the world's column and row `spot`, under a walk line at row `walk`."""
    (left, top), (width, height) = spot, size
    fill = np.asarray(Image.open(BACKDROPS / 'fill-pd-fields.png').convert('RGBA'))
    rows, columns = (np.arange(height) + top) % fill.shape[0], (np.arange(width) + left) % fill.shape[1]
    out = fill[np.ix_(rows, columns)].astype(float)
    depth = np.clip((np.arange(height) + top - walk - RAMP_FROM) / (RAMP_TO - RAMP_FROM), 0, 1) * DEPTH_MAX
    out[..., :3] += (SHADE - out[..., :3]) * depth[:, None, None]

    return out.round().astype(np.uint8)


def toned(pixels, change):
    """Lighter (over 0) or darker by `change`, a share for every pixel, toward straw or the clay's shade."""
    rgb = pixels[..., :3].astype(float)
    light, dark = np.clip(change, 0, 1)[..., None], np.clip(-change, 0, 1)[..., None]
    rgb += (np.array((214, 196, 160)) - rgb) * light
    rgb += (SHADE - rgb) * dark
    pixels[..., :3] = rgb.round().astype(np.uint8)

    return pixels
