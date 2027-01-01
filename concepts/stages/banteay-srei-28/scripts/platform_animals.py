"""The small animals of the Central Platform, four poses each off one painting (`chatgpt/platform/animal-poses.png`), all on one
sheet so they share their colours. A pose keeps its place in its cell, so only what moves moves.

    fx/plat-egret-*.png, plat-lizard-*, plat-butterfly-*, plat-dove-*

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python platform_animals.py [folder]
"""
import sys
from pathlib import Path

from PIL import Image

from court_animals import poses
from sd_art import BACKDROPS, MISSION, cleared, graded
from sd_one_sheet import pixelized

COLOURS = 28
TONE = {'multiply': (0.96, 0.98, 0.97), 'saturation': 0.84}
# painted row of the feet, how tall a cell is over it, size
ANIMALS = {
    'egret': (353, 336, 0.098),
    'lizard': (516, 110, 0.065),
    'butterfly': (742, 148, 0.05),
    'dove': (985, 200, 0.074),
}

if __name__ == '__main__':
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else BACKDROPS / 'fx'
    painting = graded(cleared(Image.open(MISSION / 'chatgpt/platform/animal-poses.png')), **TONE)
    parts = [(f'{name}-{i}', part) for name, spot in ANIMALS.items() for i, part in enumerate(poses(painting, *spot))]
    for (name, _), picture in zip(parts, pixelized('plat-poses', [part for _, part in parts], COLOURS)):
        picture.save(out / f'plat-{name}.png', optimize=True)
        print(name, picture.size, picture.getbbox())
