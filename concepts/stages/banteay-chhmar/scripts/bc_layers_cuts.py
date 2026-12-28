"""The things the lake-side scenery is set with, each cut from a painting or from a ChatGPT picture at the
size it has in the world. A cut is made once a run.
"""
from functools import lru_cache

import numpy as np
from PIL import Image

from bc_art import MISSION, painting, trimmed
from bc_layers_kit import LIGHT
from bc_pieces import grown, pieces


def chatgpt(name, width, colours=32):
    return painting(str(MISSION / 'chatgpt' / f'{name}.png'), width, colours)


@lru_cache(None)
def temple(width):
    """The whole far side of the moat: a gate, five calm towers, trees behind."""
    return trimmed(chatgpt('far-temple', width))


@lru_cache(None)
def houses(width):
    """Two stilt houses, a barn, a rack of silk, a kitchen and a sugar palm, off the red strip they stand on."""
    whole = chatgpt('village-houses', width)
    strip = round(whole.width * 0.0145)
    base = trimmed(whole)

    return [piece for piece in pieces(base.crop((0, 0, base.width, base.height - strip)), 2, 60)]


@lru_cache(None)
def parts(name, width=None):
    return pieces(painting(name, width), 2, 40)


@lru_cache(None)
def slice_of(name, left, right, width=None):
    """The things between two columns of a painting, given in shares of its width: where grass joins them."""
    whole = painting(name, width)
    piece = whole.crop((round(left * whole.width), 0, round(right * whole.width), whole.height))

    return max(pieces(piece, 2, 40), key=lambda each: each.width * each.height)


def rick(width=None):
    return slice_of('baray-mid', 0.388, 0.532, width)


# where the fig stands in the heap's painting at 560 wide, between a door and a ruin: from a row on, its first
# and last column
FIG = [(0, 175, 333), (108, 181, 308), (121, 202, 308), (160, 196, 303)]


@lru_cache(None)
def fig(width=None):
    """The pale rooted fig of the heap's painting, alone."""
    whole = painting('heap-mid', width)
    share = whole.width / 560
    rows, columns = np.mgrid[:whole.height, :whole.width] / share
    kept = np.zeros(rows.shape, bool)
    for from_row, left, right in FIG:
        kept = np.where(rows >= from_row, (columns >= left) & (columns < right), kept)

    pixels = np.asarray(whole).copy()
    pixels[~kept] = 0

    return max(pieces(Image.fromarray(pixels), 2, 40), key=lambda each: each.width * each.height)


@lru_cache(None)
def skies(width=360):
    """ChatGPT's clouds: four flat ones, four heaped, four torn. Their outline goes with the ramp of tones."""
    return pieces(chatgpt('clouds', width), 2, 12)


@lru_cache(None)
def leaves(width=390):
    """Dark plants for the front: reeds, lotus, fern, taro, straw, a root, stones, a creeper."""
    return pieces(chatgpt('front-plants', width), 3, 260)


@lru_cache(None)
def palms(width=504):
    """Single sugar palms out of the far baray painting: what is darker than the woods behind them, its
    lit leaves with it. Those that touch a neighbour are left out."""
    whole = painting('baray-far-r2b', width)
    scale = width / 504
    pixels = np.asarray(whole).copy()
    dark = (pixels[..., 3] > 0) & (pixels[..., :3] @ LIGHT < 112) & (pixels[..., 0] < pixels[..., 2] + 40)
    pixels[~(~grown(~grown(dark, 2), 2))] = 0
    band = Image.fromarray(pixels).crop((0, int(66 * scale), whole.width, int(143 * scale)))

    return [piece for piece in pieces(band, 1, 40)
            if 17 * scale < piece.width < 34 * scale and piece.height > 44 * scale]


@lru_cache(None)
def mound(width=504):
    """The old red tower on its mound with two bare trees."""
    whole = painting('baray-far-r2b', width)
    scale = width / 504
    pixels = np.asarray(whole).astype(int)
    red = (pixels[..., 3] > 0) & (pixels[..., 0] > pixels[..., 2] + 34) & (pixels[..., 0] > pixels[..., 1] + 26)
    box = [int(edge * scale) for edge in (176, 90, 360, 142)]
    out = np.where(red[..., None], pixels, 0).astype(np.uint8)

    return max(pieces(Image.fromarray(out).crop(box), 2, 40), key=lambda piece: piece.width)
