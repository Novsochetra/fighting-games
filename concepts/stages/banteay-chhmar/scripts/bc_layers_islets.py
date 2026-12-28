"""What stands in the lake before the wall: islets with trees and a red shrine, a broken row of old arches, the
drowned gate tower, the carved outer wall, and lotus on three planes.
"""
from functools import lru_cache

import numpy as np
from PIL import Image

from bc_art import painting
from bc_layers_cuts import chatgpt, parts
from bc_layers_kit import aired, blank, few, mirror, mirrored, relit, shoreline, stand
from bc_layers_lake import field
from bc_layers_temple_carving import carving
from bc_layers_temple_masonry import CLEAR, courses, laid, moulding, petals
from bc_layers_temple_wall_paint import coloured

SILVER = '#c3d4cf'
FAR_LEAVES = ['#5f9a98', '#5a8a78', '#7ba383', '#b4c79a']
LEAVES = ['#2c6c74', '#3a705c', '#5b8d5c', '#a3b974']
NEAR_LEAVES = ['#1a525e', '#2c5c50', '#4b7f52', '#93ad64']
# lotus of three planes: the rows it lies on, its colours, how rare it is and how often it flowers
FAR_FIELD = {'rows': (112, 122), 'tones': FAR_LEAVES, 'gaps': 0.2, 'bloom': 0.16, 'step': 2}
FIELD = {'rows': (134, 149), 'tones': LEAVES, 'gaps': 0.22, 'bloom': 0.16, 'step': 3}
NEAR_FIELD = {'rows': (163, 184), 'tones': NEAR_LEAVES, 'gaps': 0.1, 'bloom': 0.14, 'step': 6}


def islet(canvas, piece, x, water, deep=22):
    """A thing on its own ground in the lake: its foot in the water, its image broken under it."""
    piece = piece.crop(piece.getchannel('A').getbbox())
    stand(canvas, piece, x, water - 1)
    canvas = mirror(canvas, piece, x, water, {'deep': deep, 'water': '#5f9a9a', 'share': 0.4, 'seed': x})

    return shoreline(canvas, x - 5, x + piece.width + 5, water, '#eef2dc', x + 1, 0.6)


def middle():
    """Islets far enough apart for quiet water, lotus between them."""
    shrine, storks, cluster, stall = parts('cause-mid', 504)[:4]
    out = blank(1604)
    for i, (left, right) in enumerate([(20, 330), (560, 700), (880, 1130), (1200, 1400), (1470, 1600)]):
        out = field(out, (left, right), {**FAR_FIELD, 'seed': 60 + i})

    standing = [(shrine, 470, 113, 0.42), (storks, 684, 115, 0.26), (mirrored(cluster), 806, 114, 0.3),
                (stall, 1010, 116, 0.24)]
    for piece, x, water, share in standing:
        out = islet(out, aired(piece, SILVER, share, 18), x, water)

    return few(out, 32)


@lru_cache(None)
def outer_wall():
    """The moat's own wall: a register of boats over one of fish, a cap of petals, broken down at its left end."""
    wide, tall = 300, 92
    wall = courses(wide, tall, 71, (8, 11), (14, 28))
    for rows, foot in [((1, 38), 46), ((76, 115), 86)]:
        tones = carving('wall-boats', rows, 1, (0, wide - 34))
        laid(wall, tones, 34, foot - tones.shape[0])

    laid(wall, petals(wide, 72, 9, 7), 0, 0)
    laid(wall, moulding(wide, [4, 3, 1, 0], 73), 0, tall - 4)
    line = np.zeros(wide, int)
    for left, right, row in [(0, 14, 74), (14, 24, 58), (24, 44, 40), (44, 58, 22), (58, 70, 8)]:
        line[left:right] = row
    rows = np.arange(tall)[:, None]
    wall[rows < line[None]] = CLEAR
    wall[(rows == line[None])] = 4
    kinds = np.zeros(wall.shape, int)
    kinds[rows[:, 0] > tall - 12] = 4

    return relit(coloured(wall, kinds), ['#2f4c56', '#58706f', '#85907f', '#aead92', '#dcd4b0'], 6)


@lru_cache(None)
def kapok():
    """The bare tree of the gallery's painting, without the scaffold that stands under its branches."""
    whole = painting('gallery-mid', 400)
    piece = whole.crop((round(0.748 * whole.width), 0, whole.width, whole.height))
    piece = piece.crop(piece.getchannel('A').getbbox())
    pixels = np.asarray(piece).copy()
    pixels[round(0.36 * piece.height):, :round(0.075 * whole.width)] = 0
    out = Image.fromarray(pixels)

    return out.crop(out.getchannel('A').getbbox())


def near():
    """Old arches in a row, broken off, and a tall bare tree on its islet."""
    out = blank(1310)
    for i, (left, right) in enumerate([(-20, 350), (1010, 1290)]):
        out = field(out, (left, right), {**FIELD, 'gaps': 0.25, 'seed': 80 + i})

    standing = [(chatgpt('causeway-arches', 300), 680, 146, 0.3, 34), (kapok(), 1196, 144, 0.16, 30)]
    for piece, x, water, share, deep in standing:
        out = islet(out, aired(piece, SILVER, share, 24), x, water, deep)

    return few(out, 32)


@lru_cache(None)
def gate():
    whole = chatgpt('drowned-gate', 140)

    return whole.crop(whole.getchannel('A').getbbox())


MOAT_NEAR = 1290


def moat_near():
    """The gate tower whole and mirrored in its quiet, then the moat's own carved wall."""
    out = blank(2185 - MOAT_NEAR)
    for i, (left, right) in enumerate([(1290, 1510), (1680, 1880)]):
        out = field(out, (left - MOAT_NEAR, right - MOAT_NEAR), {**FIELD, 'gaps': 0.2, 'seed': 84 + i})

    for piece, x, share, deep in [(gate(), 1598, 0.07, 40), (outer_wall(), 1886, 0.14, 40)]:
        out = islet(out, aired(piece, SILVER, share, 24), x - MOAT_NEAR, 150, deep)

    return few(out, 32)


def lotus():
    """The nearest leaves on the moat, under the boat's rail; long gaps of open water between the drifts."""
    out = blank(1700)
    for i, (left, right) in enumerate([(60, 420), (760, 1010), (1290, 1580)]):
        out = field(out, (left, right), {**NEAR_FIELD, 'seed': 90 + i})

    return few(out, 24)
