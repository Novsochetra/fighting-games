"""What the pictures of Baray's Edge share: the pieces they are cut from, and the light they stand in,
a warm olive in the sun and a jade shade, with no plum and no emerald.
"""
from functools import lru_cache

import numpy as np
from PIL import Image

from np_art import MISSION, painting, pieces
from np_fit import folded

TALL = 216
LIGHT = np.array([0.3, 0.59, 0.11])


def blank(width, height=TALL):
    return Image.new('RGBA', (width, height))


@lru_cache(maxsize=None)
def drawn(name, width=None, colours=48):
    """A picture of the lead's from ../chatgpt/, on `width` game pixels."""
    return painting(str(MISSION / 'chatgpt' / f'{name}.png'), width=width, colours=colours)


@lru_cache(maxsize=None)
def parts(name, width=None, gap=0, smallest=12):
    return pieces(painting(name, width=width), gap=gap, smallest=smallest)


def lit(picture, warm=(1.0, 1.0, 1.0), saturation=1.0, shade='#1f4a48', deep=0.0, below=105):
    """Sun and shade: the light tones multiplied by `warm`, the dark ones `deep` of the way to
    `shade`, so that plum and black turn to jade."""
    pixels = np.asarray(picture.convert('RGBA')).astype(float)
    rgb = pixels[..., :3]
    light = (rgb @ LIGHT)[..., None]
    rgb = (light + (rgb - light) * saturation) * np.array(warm)
    share = np.clip((below - light) / below, 0, 1) * deep
    tone = np.array([int(shade[i:i + 2], 16) for i in (1, 3, 5)], float)
    rgb = rgb * (1 - share) + (tone * (0.55 + light / 160)) * share
    out = np.dstack([np.clip(rgb, 0, 255), pixels[..., 3]]).round().astype(np.uint8)
    out[out[..., 3] == 0] = 0

    return Image.fromarray(out)


def unplummed(picture):
    """Violet and slate shade swung round to jade and warm grey, tone for tone."""
    pixels = np.asarray(picture.convert('RGBA')).astype(float)
    red, green, blue = (pixels[..., i].copy() for i in range(3))
    over = np.clip(blue - green, 0, None)
    pixels[..., 0] = red - over * 0.75
    pixels[..., 1] = green + over * 0.55
    pixels[..., 2] = blue - over * 0.25
    pixels[pixels[..., 3] == 0] = 0

    return Image.fromarray(np.clip(pixels, 0, 255).round().astype(np.uint8))


def lay(canvas, piece, x, foot):
    """The piece with its left edge at x and its last row just above `foot`, cut by the canvas."""
    top = foot - piece.height
    box = (max(-x, 0), max(-top, 0))
    if box[0] < piece.width and box[1] < piece.height:
        canvas.alpha_composite(piece, (max(x, 0), max(top, 0)), box)

    return canvas


def mirrored(picture):
    return picture.transpose(Image.FLIP_LEFT_RIGHT)


def cut_below(picture, rows):
    return picture.crop((0, 0, picture.width, picture.height - rows))


def few(picture, colours=32):
    return folded(picture, colours)


def olived(picture):
    """The painted leaves' emerald turned to the olive jade of the rest of the lake."""
    pixels = np.asarray(picture).astype(float)
    red, green, blue = (pixels[..., i].copy() for i in range(3))
    leaf = (green > red + 26) & (green > blue + 26)
    pixels[leaf, 0] = red[leaf] + (green - red)[leaf] * 0.5
    pixels[leaf, 1] = green[leaf] * 0.86
    pixels[leaf, 2] = blue[leaf] + (green - blue)[leaf] * 0.24

    return Image.fromarray(pixels.round().astype(np.uint8))


def edged(picture, line=(43, 35, 34)):
    """A thin dark line round it, warm and never black."""
    solid = np.asarray(picture)[..., 3] > 0
    near = np.zeros_like(solid)
    near[1:] |= solid[:-1]
    near[:-1] |= solid[1:]
    near[:, 1:] |= solid[:, :-1]
    near[:, :-1] |= solid[:, 1:]
    out = np.asarray(picture).copy()
    out[near & ~solid] = (*line, 255)

    return Image.fromarray(out)
