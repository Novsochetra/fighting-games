"""The water animals of the Moat, four poses each off two paintings, all on one sheet so they share their colours. A pose
keeps its place in its cell, so only what moves moves; the duckling is the duck, smaller.

    fx/moat-egret-*.png, moat-cormorant-*, moat-duck-*, moat-duckling-*, moat-kingfisher-*, moat-monitor-*

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python moat_animals.py [folder]
"""
import sys
from pathlib import Path

from PIL import Image

from sd_art import BACKDROPS, MISSION, cleared, graded
from sd_one_sheet import pixelized

MOAT = MISSION / 'chatgpt/moat'
CELL = 384
COLOURS = 31
TONE = {'multiply': (0.98, 0.98, 0.98), 'saturation': 0.88}
BRIGHT = {'multiply': (0.98, 0.98, 0.98), 'saturation': 0.76}
# painting, painted row of the feet, how tall a cell is over it, how far it begins to the right, size and tone
ANIMALS = {
    'egret': ('egret-cormorant', 438, 350, 0, 0.092, TONE),
    'cormorant': ('egret-cormorant', 914, 300, 8, 0.085, TONE),
    'duck': ('small-animal', 241, 160, 0, 0.066, TONE),
    'duckling': ('small-animal', 241, 160, 0, 0.044, TONE),
    'kingfisher': ('small-animal', 602, 230, 0, 0.08, BRIGHT),
    'monitor': ('small-animal', 896, 120, 0, 0.125, TONE),
}


def poses(name, paintings):
    file, foot, tall, begins, scale, tone = ANIMALS[name]
    picture = graded(paintings[file], **tone)
    size = round(CELL * scale), round(tall * scale)
    lefts = [CELL * i + begins for i in range(4)]

    return [(picture.crop((left, foot - tall, left + CELL, foot)), size) for left in lefts]


if __name__ == '__main__':
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else BACKDROPS / 'fx'
    paintings = {file: cleared(Image.open(MOAT / f'{file}-poses.png')) for file, *_ in ANIMALS.values()}
    parts = [(f'{name}-{i}', part) for name in ANIMALS for i, part in enumerate(poses(name, paintings))]
    for (name, _), picture in zip(parts, pixelized('moat-poses', [part for _, part in parts], COLOURS)):
        picture.save(out / f'moat-{name}.png', optimize=True)
        print(name, picture.size)
