"""What stands before the road is dimmed until its outlines are black. The shade of this mission is a deep
jade: the darkest pixels take one of three inks, so an outline stays one line of one colour."""
import numpy as np
from PIL import Image

LIGHT = np.array([0.3, 0.59, 0.11])
# (a pixel darker than this, takes this ink), from the darkest
INKS = [(8, (8, 21, 20)), (16, (12, 29, 27)), (22, (18, 38, 34))]


def inked(picture):
    pixels = np.asarray(picture.convert('RGBA')).copy()
    light = pixels[..., :3] @ LIGHT
    solid = pixels[..., 3] > 0
    for edge, ink in reversed(INKS):
        pixels[solid & (light < edge), :3] = ink

    return Image.fromarray(pixels)
