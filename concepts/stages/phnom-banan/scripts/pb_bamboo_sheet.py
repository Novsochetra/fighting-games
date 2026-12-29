"""All the bamboo of a zone through the user's Pixelize in one run. What a zone builds asks for its pieces one by one
with `on_pixels`; `through_pixelize` lets it ask twice: first only to gather the big paintings, then, with all of them
pixelized on one sheet in one set of colours, to build with what came back."""
import hashlib

import numpy as np
from PIL import Image

from pb_one_sheet import pixelized

SCALE = 10
asked, given = {}, {}


def key_of(sheet):
    return sheet.size, hashlib.sha1(sheet.tobytes()).hexdigest()


def on_pixels(sheet):
    """a set-together painting on the game's pixels; a plain board while they are still being gathered"""
    key, size = key_of(sheet), (sheet.width // SCALE, sheet.height // SCALE)
    if key in given:
        return np.asarray(given[key]).copy()

    asked[key] = (sheet.crop((0, 0, size[0] * SCALE, size[1] * SCALE)), size)

    return np.full((size[1], size[0], 4), 255, np.uint8)


def enlarged(small):
    """a small picture of the game as large as a painting, to go through Pixelize with the bamboo it is set on"""
    return small.resize((small.width * SCALE, small.height * SCALE), Image.NEAREST)


def through_pixelize(name, colours, build):
    asked.clear()
    given.clear()
    build()
    # the tall ones first, so that the sheet stays small
    keys = sorted(asked, key=lambda key: -asked[key][1][1])
    given.update(zip(keys, pixelized(name, [asked[key] for key in keys], colours)))

    return build()
