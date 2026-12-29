"""The pieces cut from the ordered pictures in `chatgpt/`, which take the place of the older
paintings wherever they show the same thing."""
from functools import lru_cache

import numpy as np
from PIL import Image

from pb_art import MISSION, painting
from pb_dress_day_tools import trim
from pb_index import boxes_of


@lru_cache(maxsize=None)
def ordered(name, width=None):
    return painting(str(MISSION / 'chatgpt' / f'{name}.png'), width=width)


def thing(name, index=0, width=None):
    picture = ordered(name, width)

    return trim(picture.crop(tuple(boxes_of(picture)[index])))


def retoned(picture, hues, change):
    """`change(h, s, v)` for every pixel whose hue (0 to 255) lies in `hues`."""
    hsv = np.asarray(picture.convert('RGB').convert('HSV')).astype(float)
    found = (hsv[..., 0] >= hues[0]) & (hsv[..., 0] <= hues[1]) & (hsv[..., 1] > 60)
    for channel, new in enumerate(change(hsv[..., 0], hsv[..., 1], hsv[..., 2])):
        hsv[..., channel] = np.where(found, np.clip(new, 0, 255), hsv[..., channel])
    out = Image.fromarray(hsv.astype(np.uint8), 'HSV').convert('RGB').convert('RGBA')
    out.putalpha(picture.getchannel('A'))

    return out


def olive(picture):
    """Leaves turned from bright yellow-green to olive."""
    return retoned(picture, (36, 90), lambda hue, sat, value: (hue + 4, sat * 0.82, value * 0.88))


def aged(picture):
    """The wheel's bamboo from bright green to aged gold-brown."""
    return retoned(picture, (30, 90),
                   lambda hue, sat, value: (27 + (hue - 30) * 0.12, sat * 0.86, value * 0.98))
