"""Undergrowth for the western zones: tufts, ferns, leaf heaps and stones off the dressing sheets, strewn
along a foot line so that no tree, tower or wall is seen to end on bare ground.
"""
import numpy as np
from PIL import Image

from scipy import ndimage

from sp_art import shrunk
from sp_layers_west_kit import folded, hazed, image, piece, quilted, rgba, sheet, toned

MIDDLE = 'terrace-mid'
DRESS = {
    'grass': ('tile-forest-dress-r2', (59, 95, 209, 337)),
    'cycad': ('tile-forest-dress-r2', (237, 171, 430, 338)),
    'litter': ('tile-forest-dress-r2', (434, 257, 653, 338)),
    'branch': ('tile-forest-dress-r2', (678, 226, 928, 337)),
    'stone': ('tile-forest-dress-r2', (58, 514, 273, 677)),
    'fern': ('tile-forest-dress-r2', (511, 512, 637, 677)),
    'seedling': ('tile-forest-dress-r2', (1126, 501, 1334, 676)),
    'reeds': ('tile-moat-dress-r2', (52, 113, 191, 367)),
    'lotus': ('tile-moat-dress-r2', (209, 132, 430, 368)),
    'bank-grass': ('tile-moat-dress-r2', (40, 521, 191, 624)),
    'rock': ('tile-ravine-dress-r2b', (52, 184, 268, 318)),
    'straw': ('tile-ravine-dress-r2b', (312, 146, 465, 318)),
    'thorn': ('tile-ravine-dress-r2b', (486, 153, 743, 318)),
    'stump': ('tile-ravine-dress-r2b', (247, 427, 439, 650)),
}


def plant(name, height=None):
    return piece(*DRESS[name], height)


def without_wall(picture):
    # the bricks that show over the crowns are taken off from the top down, so the crowns end round
    values = rgba(picture)
    red, green, light = values[..., 0], values[..., 1], values[..., :3].mean(axis=2)
    leaf = ndimage.binary_opening((green > red * 0.66) & (light > 58), iterations=1)
    leaf = ndimage.binary_closing(leaf, iterations=3)
    tops = np.where(leaf.any(axis=0), leaf.argmax(axis=0), picture.height)
    tops = ndimage.grey_opening(tops, 31)
    values[np.arange(picture.height)[:, None] < tops[None]] = 0

    return image(values)


def crowns(width, seed, height=None, wall=True):
    # crowns shoulder to shoulder, blue, olive and gold: the only wood painted from above its middle
    whole = sheet(MIDDLE)
    top = round(whole.height * (0.715 if wall else 0.655))
    parts = [whole.crop((left, top, right, whole.height)) for left, right in ((0, 190), (150, 345), (290, whole.width - 4))]
    row = quilted(parts, width if height is None else width * 3, 14, seed)
    row = row if wall else without_wall(row)

    return row if height is None else shrunk(folded(row, 28), height=height).crop((0, 0, width, height))


def strewn(width, foot, kinds, *, every, seed, tall=(8, 16), rows=216):
    # `kinds` = {name: how often}; each stands `every` px or so from the last, its foot by row `foot`
    rng = np.random.default_rng(seed)
    names = list(kinds)
    share = np.array([kinds[name] for name in names], float) / sum(kinds.values())
    out = Image.new('RGBA', (width, rows))
    x = -8
    while x < width:
        cut = plant(rng.choice(names, p=share), int(rng.integers(*tall)))
        whole = Image.new('RGBA', out.size)
        whole.paste(cut, (x, foot + int(rng.integers(0, 4)) - cut.height))
        out.alpha_composite(whole)
        x += int(every * rng.uniform(0.4, 1.6))

    return out


def silhouette(picture, shade, share=0.72, rim=None):
    # a front piece: its own forms kept faint in the zone's shade, its upper left edge lit
    values = rgba(hazed(toned(picture, 0.7, 0.7), shade, share))
    solid = values[..., 3] > 0
    if rim is not None:
        edge = solid & ~(np.roll(solid, 1, axis=0) & np.roll(solid, 1, axis=1))
        values[edge, :3] += (np.array(rim) - values[edge, :3]) * 0.5

    return image(values)
