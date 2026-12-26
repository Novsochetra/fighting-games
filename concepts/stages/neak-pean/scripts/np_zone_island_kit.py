"""What the Island's pictures share: the lead's paintings on the game's pixels in their own colours, and
the air between them. Pictures of `chatgpt/rework/` go by `reworked`.
"""
from functools import lru_cache

import numpy as np
from PIL import Image

from np_art import MISSION, painting, pieces, trimmed
from np_water_tools import blended

TALL = 216
HORIZON = 98
LIGHT = np.array([0.3, 0.59, 0.11])
AIR = (176, 218, 226)


def blank(width, height=TALL):
    return Image.new('RGBA', (width, height))


@lru_cache(maxsize=None)
def drawn(name, width=None, colours=48):
    return trimmed(painting(str(MISSION / 'chatgpt' / f'{name}.png'), width=width, colours=colours))


@lru_cache(maxsize=None)
def reworked(name, width, colours=40, keyed=True):
    return painting(str(MISSION / 'chatgpt/rework' / f'{name}.png'), width=width, colours=colours, keyed=keyed)


@lru_cache(maxsize=None)
def part(name, index):
    return pieces(painting(name))[index]


def values_of(picture):
    return np.asarray(picture.convert('RGBA')).astype(float)


def picture_of(values):
    out = np.clip(values, 0, 255).round().astype(np.uint8)
    out[out[..., 3] == 0] = 0

    return Image.fromarray(out)


def unplummed(picture):
    """The painter's own colours, but no plum in their shade: what is purple there turns to brown."""
    values = values_of(picture)
    red, green, blue = (values[..., i] for i in range(3))
    values[..., 1] = green + np.maximum(np.minimum(red, blue) - green, 0) * 0.75

    return picture_of(values)


def aired(picture, share, colour=AIR):
    values = values_of(picture)
    values[..., :3] = blended(values[..., :3], colour, share)

    return picture_of(values)


def lay(canvas, piece, x, foot):
    """The piece's left edge at x and its last row just above `foot`, cut by the canvas."""
    top = foot - piece.height
    box = (max(-x, 0), max(-top, 0))
    if box[0] < piece.width and box[1] < piece.height:
        canvas.alpha_composite(piece, (max(x, 0), max(top, 0)), box)

    return canvas


def flipped(picture):
    return picture.transpose(Image.FLIP_LEFT_RIGHT)


def still(piece, share, fall=0.7):
    """The piece upside down in the water: its rows pulled sideways and gaps of light between them."""
    values = values_of(piece.transpose(Image.FLIP_TOP_BOTTOM))[::2]
    tall = len(values)
    for row in range(tall):
        values[row] = np.roll(values[row], (0, 1, 1, 0, -1)[row % 5], axis=0)
        values[row, :, 3] = (values[row, :, 3] > 0) * 255 * (0 if row % 4 == 3 else share * (1 - fall * row / tall))

    return picture_of(values)
