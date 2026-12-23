"""The stones of the court out of the set pieces (heap-props.png), in the heap's own inks."""
from functools import lru_cache

import numpy as np
from PIL import Image, ImageOps

from bm_art import pieces, snapped
from bm_inks import MOSS, STONE
from bm_kit_heap_light import patchy
from bm_pieces import WEIGHTS
from bm_scene_sanctuary_inks import BLUES
from bm_scene_sanctuary_trees import SETS

# the sheet's own pixels are 5.66 of the picture's
SHEET = 271
# how light a painted stone is, and its step on a ramp of eight
STEPS = ((44, 0.4), (56, 0.8), (70, 1.4), (90, 2.2), (120, 3.0), (132, 3.4), (145, 4.0), (172, 4.7), (196, 5.4))
NAMES = ('tall', 'short', 'long', 'bench', 'petals', 'camp')


@lru_cache
def sheet():
    found = pieces(snapped(SETS / 'heap-props.png', width=SHEET))

    return dict(zip(NAMES, (picture for _, picture in found)))


def onto_steps(image, colours, steps=STEPS, darker=0.0):
    pixels = np.asarray(image.convert('RGBA')).copy()
    at, to = zip(*steps)
    tones = np.interp(pixels[..., :3] @ WEIGHTS, at, to) - darker
    solid = pixels[..., 3] > 0
    pixels[solid, :3] = colours[np.clip(tones.round().astype(int), 0, len(colours) - 1)][solid]
    pixels[~solid] = 0

    return Image.fromarray(pixels)


def stone(name, odd=False, darker=0.0):
    return onto_steps(sheet()[name], BLUES if odd else STONE['heap'], darker=darker)


def mossed(image, seed, share=0.35, thick=3):
    """Moss on whatever looks up, a few rows deep and hanging a pixel or two lower here and there."""
    pixels = np.asarray(image).copy()
    solid = pixels[..., 3] > 0
    light = pixels[..., :3] @ WEIGHTS
    size = image.size
    patch = patchy(size, (9, 40), seed) + patchy(size, (3, 3), seed + 1) * 0.3
    # a row's own upper edge: air over it, or the dark line under the course over it
    up = solid & (~np.roll(solid, 1, 0) | (np.roll(light, 1, 0) < 60)) & (light > 100)
    up[0] = solid[0]
    wet = patch > np.quantile(patch, 1 - share)
    for step in range(thick):
        here = np.roll(up & wet, step + 1, 0) & solid & (patchy(size, (2.4, 2), seed + 3 + step) > -0.7 + step * 0.4)
        pixels[here, :3] = MOSS['heap'][3 - step if step else 4]

    return Image.fromarray(pixels)


def rows(image, first, last):
    return image.crop((0, first, image.width, last))


def stack(width, *items):
    """(picture, left) one under another."""
    out = Image.new('RGBA', (width, sum(picture.height for picture, _ in items)))
    top = 0
    for picture, left in items:
        out.alpha_composite(picture, (left, top))
        top += picture.height

    return out


def turned(image, carved=(0, 0)):
    """The other way about, and still lit from the left: in every row each stone's own run of paint, from
    dark line to dark line, is turned back again, but in the `carved` rows."""
    pixels = np.asarray(ImageOps.mirror(image)).copy()
    held = (pixels[..., 3] > 0) & (pixels[..., :3] @ WEIGHTS > 52)
    held[carved[0]:carved[1]] = False
    for row, line in zip(pixels, held):
        edges = np.flatnonzero(np.diff(np.concatenate([[0], line.astype(int), [0]])))
        for first, last in zip(edges[::2], edges[1::2]):
            row[first:last] = row[first:last][::-1].copy()

    return Image.fromarray(pixels)
