"""The raiders' crowbars against the wall under the camp, in lines of the wall's own blue: whoever fights before
them has the only dark line there."""
import numpy as np
from PIL import Image

from bm_art import BACKDROPS, home_of
from bm_kit_matter import ramp

LINES = ramp('#2b4c69', '#34587a')
WEIGHTS = np.array([0.3, 0.59, 0.11])


def crowbars():
    pixels = np.asarray(Image.open(home_of(BACKDROPS / 'dress/pass-crowbars.png')).convert('RGBA')).copy()
    light = pixels[..., :3] @ WEIGHTS
    solid = pixels[..., 3] == 255
    pixels[solid & (light < 40), :3] = LINES[0]
    pixels[solid & (light >= 40) & (light < 62), :3] = LINES[1]
    bright = solid & (light > 175)
    pixels[bright, :3] = (pixels[bright, :3] * 0.6 + np.array([112, 152, 172]) * 0.4).round()

    return Image.fromarray(pixels)
