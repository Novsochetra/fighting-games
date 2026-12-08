"""Cutting tools for the Bokor paintings: Preah Vihear's (`pv_cut.py`, on Phnom Kulen's) pointed at
~/ComfyUI-Shared/output/bokor, and what this stage adds: fog, light and rain painted on flat black
turned into white paint whose cover is its brightness (so the game draws it as a plain layer), and
the cool tint every keyed sheet is leaned to per zone.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / 'preah-vihear/scripts'))
import pv_cut  # noqa: E402
from pv_cut import (  # noqa: E402,F401
    array, colour_count, despeckled, fold, frames, keyed, light_pieces, matched, painting, picture, pieces, resized,
    sheet_pieces,
    sliced_edges, trimmed, unkeyed,
)

PAINTINGS = Path.home() / 'ComfyUI-Shared/output/bokor'
pv_cut.PAINTINGS = PAINTINGS
WIDE = 504 / 1568

# each zone's light, as prompts.md words it, as a colour the keyed sheets lean toward and the
# haze its far layers sink into (plan.md, "Mood and light")
AIR = {
    'road': (184, 200, 196),
    'heath': (192, 204, 202),
    'terrace': (168, 184, 188),
    'cellar': (150, 176, 172),
    'roof': (124, 152, 168),
}


def glow(name, scale, box=None, gain=1.0, tint=None):
    # cover is brightness, so drawn as an ordinary picture it adds onto what it lies over
    image = unkeyed(name, scale, box)
    values = array(image)
    cover = np.clip(values.max(axis=2) * gain, 0, 255)
    colour = values / np.maximum(values.max(axis=2, keepdims=True), 1) * 255
    if tint is not None:
        colour[...] = tint

    out = np.dstack([colour, cover])
    out[cover < 6] = 0

    return picture(out)


def leaned(image, air, share):
    values = array(image.convert('RGBA'))
    solid = values[..., 3] > 0
    values[solid, :3] += (np.array(air) - values[solid, :3]) * share

    return picture(values)


def no_pink(image):
    # nothing keyed may be pink: a pink or violet fringe folds to rust or slate
    values = array(image.convert('RGBA'))
    red, green, blue = values[..., 0], values[..., 1], values[..., 2]
    pink = (red > 140) & (blue > green + 30) & (red > blue)
    violet = (blue > red + 10) & (red > green + 25)
    values[pink, :3] = (150, 84, 52)
    values[violet, :3] = (52, 72, 88)

    return picture(values)


def sheet(name, scale, join=9, box=None):
    return [no_pink(piece) for piece in pieces(name, scale, box, join)]


def even(image):
    if image.width % 2 == 0:
        return image

    padded = Image.new('RGBA', (image.width + 1, image.height))
    padded.paste(image, (0, 0))

    return padded
