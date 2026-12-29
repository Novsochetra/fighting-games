"""The ordered pictures the Sangker bridge is dressed from, brought into its own light: the fishermen's
long house with its thatch weathered and its ridge level, the raft on jars, the boats."""
import colorsys

import numpy as np
from PIL import Image

from pb_art import MISSION, painting
from pb_dress_day_tools import trim
from pb_index import boxes_of

ORDERED = MISSION / 'chatgpt'


def ordered(name, width=None, colours=32):
    return painting(str(ORDERED / f'{name}.png'), width, colours)


def seasoned(picture, turn=9, fade=0.72, light=0.96):
    """New orange bamboo and thatch gone the gold grey of a year in the sun; red cloth stays red."""
    values = np.asarray(picture.convert('RGBA')).copy()
    solid = values[..., 3] > 0
    kinds, back = np.unique(values[solid][:, :3], axis=0, return_inverse=True)
    out = []
    for colour in kinds:
        hue, sat, value = colorsys.rgb_to_hsv(*(colour / 255))
        if 14 <= hue * 360 <= 48:
            hue, sat, value = hue + turn / 360, sat * fade, value * light
        out.append([round(part * 255) for part in colorsys.hsv_to_rgb(hue, min(1, sat), min(1, value))])
    values[solid, :3] = np.array(out, np.uint8)[back.ravel()]

    return Image.fromarray(values)


def dry(picture):
    """Without the painted water at its foot."""
    values = np.asarray(picture).copy()
    red, blue = values[..., 0].astype(int), values[..., 2].astype(int)
    wet = blue > red + 12
    foot = np.argmax(wet.mean(axis=1) > 0.18) if (wet.mean(axis=1) > 0.18).any() else len(values)
    values[foot + 2:] = 0
    values[wet & (np.arange(len(values))[:, None] >= foot - 1)] = 0

    return trim(Image.fromarray(values))


def dyed(picture):
    """The painter's red specks in thatch and clay go brown; only cloth is red here."""
    values = np.asarray(picture.convert('RGBA')).copy()
    red, green, blue = (values[..., i].astype(int) for i in range(3))
    speck = (values[..., 3] > 0) & (red > 130) & (red > green * 1.75) & (red > blue * 1.6)
    values[speck, 1] = (red[speck] * 0.62).astype(np.uint8)
    values[speck, 2] = (red[speck] * 0.38).astype(np.uint8)

    return Image.fromarray(values)


def bridge_bit(index, width=312):
    picture = ordered('bamboo-bridge', width)
    left, top, right, bottom = boxes_of(picture)[index]

    return seasoned(dry(picture.crop((left, top, right, bottom))))


def boat(index, width=520):
    picture = ordered('bridge-boats', width)
    left, top, right, bottom = boxes_of(picture)[index]

    found = seasoned(trim(picture.crop((left, top, right, bottom))), turn=5, fade=0.8)

    return found if index == 3 else dyed(found)
