"""The things the lake's layers are composed of, cut from the mission's paintings: the island with
its tower (the same island at three sizes, nearer each zone), tree islets, palms, stilt houses,
drowned silver trees, lotus and the dark front plants.
"""
from functools import lru_cache

import numpy as np
from PIL import Image

from np_art import graded, grown, labelled, painting, pieces, trimmed
from np_fit import fitted, folded, shrunk
from np_layers_water_kit import LIGHT, relit, rgb

# what lies behind the island and the islets in the causeway paintings: sky, its shaft of light,
# cloud, the far woods and the far blue hills
SKY = ('#fdf7e5', '#f8f3e3', '#e8eccd', '#c8e2c4', '#a1d9c8', '#9ed4c6', '#f0dfae', '#e6dca8', '#f8f2d8',
       '#f0e8c0', '#d8e2c4', '#b8dcc4', '#85aea1', '#68a79d', '#89cab2', '#f2e0ad', '#ebedcb', '#7f9e86')
HILLS = ('#5e9a92', '#76aaa0', '#8fbcb0', '#4f8d88', '#a8ccbc', '#c8c6a0', '#b0b890')

SILVER = ('#4f6f6c', '#7d9a90', '#aebfae', '#d9e0ca', '#f6f4de')


def unbacked(picture, colours, near=30):
    """Every pixel close to one of the backdrop's colours cleared away, and the crumbs after."""
    pixels = np.asarray(picture.convert('RGBA')).copy()
    values = pixels[..., :3].astype(float)
    away = np.min([np.abs(values - rgb(colour)).sum(axis=2) for colour in colours], axis=0)
    pixels[away < near] = 0

    return Image.fromarray(pixels)


def big_parts(picture, smallest=30):
    """The picture without its loose crumbs, cut to its edges."""
    pixels = np.asarray(picture).copy()
    solid = pixels[..., 3] > 0
    labels, count = labelled(grown(solid, 1))
    sizes = np.bincount(labels[solid], minlength=count + 1)
    pixels[sizes[labels] < smallest] = 0

    return trimmed(Image.fromarray(pixels))


@lru_cache(maxsize=None)
def island(width):
    """The island, its tall trees and its stone tower, `width` being the whole screen it is cut
    from: 180 for far off, 260 nearer, 384 near."""
    screen = painting('mock-causeway-r2', width=width, keyed=False)
    share = width / 384
    cut = screen.crop((round(208 * share), 0, width, round(87 * share)))

    return big_parts(unbacked(cut, SKY))


@lru_cache(maxsize=None)
def islet(width=384):
    """A low wooded islet with no building, its crowns flat against the sky."""
    screen = painting('mock-causeway-r2b', width=width, keyed=False)
    share = width / 384
    cut = screen.crop((0, round(20 * share), round(134 * share), round(80 * share)))
    clean = unbacked(cut, SKY + HILLS, 34)

    # cut this small, the hill behind it is one flat straw tone
    return big_parts(unbacked(clean, ('#cbae73',), 12) if width == 260 else clean)


@lru_cache(maxsize=None)
def parts(name, width, gap=2, smallest=12):
    return pieces(painting(name, width=width), gap=gap, smallest=smallest)


def silver(piece):
    """A drowned tree bleached by the lake: the painted bark in silver-white, lit from the left."""
    return relit(piece, SILVER)


def drowned(width=240):
    """Bare silver trees: three thin ones, the great one with its nest (from the gallop's sheet) and
    the causeway's old white one."""
    sheet = painting('gallop-mid', width=width)
    stand = pieces(sheet, gap=1, smallest=20)
    thin = [silver(tree) for tree in stand if tree.height > tree.width * 2.2]
    great = [tree for tree in stand if tree.width > tree.height * 0.4 and tree.height > 60 and tree.width < tree.height]

    return thin, silver(great[0]) if great else None


def clumps():
    """Reed and lotus stands of the water plants' sheet."""
    return parts('water-plants', 171)


def reeds():
    """The reed stands without the painted mud under them."""
    stands = [(clumps()[5], 4), (clumps()[7], 4), (clumps()[2], 12)]

    return [stand.crop((0, 0, stand.width, stand.height - mud)) for stand, mud in stands]


def lily(kind, width):
    """A lotus leaf seen from the side: the painted pad `width` wide with most of its rows taken
    out, so it lies on the water. Kind 0 is bare, 1 carries its open flower."""
    pad = shrunk(clumps()[(0, 7)[kind]], width=width)

    return fitted(pad, width, max(5, pad.height * 3 // 7))


def darkened(piece, shade=(0.62, 0.74, 0.72)):
    return folded(graded(piece, shade, 0.9), 12)


def fronts(name, width):
    return [darkened(part, (0.8, 0.86, 0.84)) for part in parts(name, width, gap=2, smallest=40)]


def thinned(piece, keep=0.5):
    """A crown thinned for the far off: its darkest pixels opened to the air."""
    pixels = np.asarray(piece).copy()
    light = pixels[..., :3] @ LIGHT
    pixels[(pixels[..., 3] > 0) & (light < np.quantile(light, keep * 0.3))] = 0

    return Image.fromarray(pixels)
