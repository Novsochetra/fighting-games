"""The peacocks and the monkeys of the Causeway, eight poses each off its own painting, all on one sheet so they share
their colours. A pose keeps its place in its cell, so only what moves moves.

    fx/way-peacock-*.png, fx/way-monkey-*.png

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python way_animals.py [folder]
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

from sd_art import BACKDROPS, MISSION, cleared, graded, labelled
from sd_one_sheet import pixelized

WAY = MISSION / 'chatgpt/way'
CELL = 384
COLOURS = 28
# fewer game pixels than this are no crest, and it never comes down farther than this
CREST = 4
FARTHEST = 5
# painted rows of the feet in the upper and the lower row, how tall a cell is over them, and game pixels to a painted one
ANIMALS = {
    'peacock': {'feet': (405, 914), 'tall': 290, 'scale': 0.098, 'tone': {'multiply': (1.04, 0.98, 0.96), 'saturation': 0.82}},
    'monkey': {'feet': (423, 890), 'tall': 270, 'scale': 0.071, 'tone': {'multiply': (0.94, 0.93, 0.92), 'saturation': 0.78}},
}


def poses(name):
    animal = ANIMALS[name]
    picture = graded(cleared(Image.open(WAY / f'{name}-poses.png')), **animal['tone'])
    size = round(CELL * animal['scale']), round(animal['tall'] * animal['scale'])

    return [
        (picture.crop((CELL * i, foot - animal['tall'], CELL * (i + 1), foot)), size)
        for foot in animal['feet']
        for i in range(4)
    ]


def largest_of(solid):
    labels, count = labelled(solid)
    sizes = np.bincount(labels.ravel(), minlength=count + 1)

    return labels == sizes[1:].argmax() + 1


def in_one_piece(picture):
    """the stems of a peacock's crest are thinner than a game pixel and are lost: the crest comes down onto its head, and
    crumbs of the pose beside it go"""
    pixels = np.asarray(picture)
    body = largest_of(pixels[..., 3] > 0)
    rest = np.where(body[..., None], 0, pixels)
    out = np.where(body[..., None], pixels, 0)
    if (rest[..., 3] > 0).sum() < CREST:
        return Image.fromarray(out)

    for down in range(1, FARTHEST):
        lowered = np.roll(rest, down, 0)
        joined = np.where(out[..., 3:] > 0, out, lowered)
        if (largest_of(joined[..., 3] > 0) == (joined[..., 3] > 0)).all():
            return Image.fromarray(joined)

    return Image.fromarray(out)


if __name__ == '__main__':
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else BACKDROPS / 'fx'
    parts = [(f'{name}-{i}', part) for name in ANIMALS for i, part in enumerate(poses(name))]
    for (name, _), picture in zip(parts, pixelized('way-poses', [part for _, part in parts], COLOURS)):
        picture = in_one_piece(picture)
        picture.save(out / f'way-{name}.png', optimize=True)
        print(name, picture.size)
