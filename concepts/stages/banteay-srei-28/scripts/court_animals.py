"""The small animals of the Courts, four poses each off one painting (`chatgpt/court/animal-poses.png`), all on one sheet so
they share their colours. A pose keeps its place in its cell, so only what moves moves.

    fx/court-cat-*.png, court-myna-*, court-dove-*, court-squirrel-*

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python court_animals.py [folder]
"""
import sys
from pathlib import Path

from PIL import Image

from sd_art import BACKDROPS, MISSION, cleared, graded
from sd_one_sheet import pixelized

CELL = 384
COLOURS = 31
TONE = {'multiply': (0.97, 0.98, 0.98), 'saturation': 0.84}
# painted row of the feet, how tall a cell is over it, size
ANIMALS = {
    'cat': (239, 196, 0.09),
    'myna': (486, 205, 0.078),
    'dove': (720, 197, 0.078),
    'squirrel': (969, 165, 0.075),
}


def poses(picture, foot, tall, scale):
    size = round(CELL * scale), round(tall * scale)

    return [(picture.crop((CELL * i, foot - tall, CELL * (i + 1), foot)), size) for i in range(4)]


if __name__ == '__main__':
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else BACKDROPS / 'fx'
    painting = graded(cleared(Image.open(MISSION / 'chatgpt/court/animal-poses.png')), **TONE)
    parts = [(f'{name}-{i}', part) for name, spot in ANIMALS.items() for i, part in enumerate(poses(painting, *spot))]
    for (name, _), picture in zip(parts, pixelized('court-poses', [part for _, part in parts], COLOURS)):
        picture.save(out / f'court-{name}.png', optimize=True)
        print(name, picture.size)
