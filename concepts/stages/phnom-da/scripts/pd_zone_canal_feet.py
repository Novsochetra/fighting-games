"""Where what stands in the old canal meets the water: a dark wet band on every post and leg, and a pale
ring lying round it, its ends broken."""
import numpy as np
from PIL import Image

from pd_zone_canal_wet import SILT

WET = 0.56
# a run of columns wider than this is a hull or a bank, which has foam of its own
WIDEST = 13


def feet_at(solid, line):
    """The runs of columns, [first, past the last], of what crosses the water's row."""
    columns = np.flatnonzero(solid[line - 1])
    if not len(columns):
        return []

    runs = np.split(columns, np.flatnonzero(np.diff(columns) > 1) + 1)

    return [(int(run[0]), int(run[-1]) + 1) for run in runs]


def ringed(pixels, foot, line, tone):
    """The ring's far side is hidden by the post; its near side is a row under it, open in the middle."""
    left, right = foot
    reach = 2 + (left * 7) % 3
    for column in range(left - reach, right + reach):
        if not 0 <= column < pixels.shape[1]:
            continue

        outside = column < left or column >= right
        if outside or (column + left) % 5 < 3:
            pixels[line + (0 if outside else 1), column] = (*tone, 235 if outside else 170)


def posts_at(pixels, line):
    return [(left, right) for left, right in feet_at(pixels[..., 3] == 255, line) if right - left <= WIDEST]


def soak(pixels, line):
    """The band alone, for a post whose ring the game plays; `pixels` changes."""
    for left, right in posts_at(pixels, line):
        band = pixels[line - 2:line, left:right]
        band[..., :3] = np.where(band[..., 3:] == 255, band[..., :3] * WET, band[..., :3])


def wet_feet(picture, tone=SILT[3]):
    """The picture two rows taller, its lowest row's posts soaked and ringed."""
    line = picture.height
    pixels = np.concatenate([np.array(picture.convert('RGBA')), np.zeros((2, picture.width, 4), np.uint8)])
    posts = posts_at(pixels, line)
    soak(pixels, line)
    for post in posts:
        ringed(pixels, post, line, tone)

    return Image.fromarray(pixels)
