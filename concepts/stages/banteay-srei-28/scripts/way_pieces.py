"""The Causeway's near pieces from their paintings (`chatgpt/way/`): cut, toned and set on one sheet for Pixelize, so all
share one small set of colours; the animals have a sheet of their own. Written to `assets/backdrops/banteay-srei-dawn/dress/way-*.png`, or to the folder given.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python way_pieces.py [folder]
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

from sd_art import BACKDROPS, MISSION, cleared, graded, trimmed
from sd_one_sheet import pixelized

WAY = MISSION / 'chatgpt/way'
COLOURS = 48
# animals keep their own few colours, or the peacock loses its blue
ANIMAL_COLOURS = 20
# painted pixels to a game pixel
GALLERY = 0.2036
STONE = {'multiply': (0.9, 0.95, 0.84), 'saturation': 0.82}
RED = {'multiply': (0.86, 0.95, 0.8), 'saturation': 0.72}
WOOD = {'multiply': (0.9, 0.96, 0.88), 'saturation': 0.74}
LIVING = {'multiply': (0.96, 0.96, 0.96), 'saturation': 0.95}
DEEP = {'multiply': (1.2, 1.3, 1.2), 'saturation': 0.56}
SLEDGE = {'multiply': (0.96, 0.93, 0.9), 'saturation': 0.62}
STRAW = {'multiply': (0.9, 1.02, 0.95), 'saturation': 0.72}
TREE = {'multiply': (0.92, 0.95, 0.95), 'saturation': 0.8}

# name: painting, box in it, height in game pixels, tone
PIECES = {
    'gallery-first': ('gallery', (32, 160, 652, 636), None, RED),
    'gallery-stump': ('gallery', (632, 440, 800, 636), None, RED),
    'gallery-long': ('gallery', (836, 60, 1876, 636), None, RED),
    'gate': ('east-gate', (0, 0, 1388, 1133), 134, RED),
    'tree': ('great-tree', (0, 0, 1536, 1024), 126, TREE),
    'post-whole': ('posts', (56, 40, 240, 530), 47, STONE),
    'post-leaning': ('posts', (308, 80, 510, 530), 44, STONE),
    'post-headless': ('posts', (570, 200, 752, 530), 31, STONE),
    'post-cracked': ('posts', (822, 60, 1000, 530), 46, STONE),
    'post-sunk': ('posts', (1046, 296, 1250, 530), 22, STONE),
    'post-cloth': ('posts', (1300, 60, 1480, 530), 46, STONE),
    'bud-fallen': ('posts', (40, 810, 176, 952), 14, STONE),
    'post-fallen': ('posts', (212, 818, 592, 952), 14, STONE),
    'wall-window': ('posts', (640, 576, 1512, 952), 50, STONE),
    'sledge': ('raiders', (40, 170, 960, 460), 39, SLEDGE),
    'barricade': ('raiders', (1030, 40, 1470, 460), 50, WOOD),
    'store': ('raiders', (50, 600, 686, 972), 48, WOOD),
    'fire': ('raiders', (730, 726, 954, 972), 28, WOOD),
    'prop-frame': ('raiders', (990, 510, 1482, 972), 60, WOOD),
    'peacock-walk': ('animals', (6, 238, 412, 476), 19, LIVING),
    'peacock-stand': ('animals', (426, 158, 764, 476), 26, LIVING),
    'monkey-sit': ('animals', (782, 254, 978, 476), 15, LIVING),
    'monkey-eat': ('animals', (1006, 254, 1190, 476), 15, LIVING),
    'monkey-walk': ('animals', (1218, 278, 1530, 472), 13, LIVING),
    'dove-first': ('animals', (50, 698, 272, 844), 7, LIVING),
    'dove-second': ('animals', (326, 690, 520, 844), 7, LIVING),
    'straw-low': ('front', (74, 210, 198, 312), 10, STRAW),
    'straw-middle': ('front', (282, 158, 454, 312), 16, STRAW),
    'straw-high': ('front', (518, 50, 710, 312), 26, STRAW),
    'fern': ('front', (810, 26, 1470, 334), 30, TREE),
    'drum': ('front', (34, 418, 594, 632), 24, STONE),
    'heap': ('front', (658, 442, 1042, 632), 19, STONE),
    'lamp': ('front', (1098, 434, 1238, 628), 19, LIVING),
    'jar': ('front', (1306, 418, 1498, 632), 21, WOOD),
    # its floor is painted a little from above: only the planks' front edge stays
    'stage': ('wood', (40, 232, 640, 500), 40, WOOD),
    'logs': ('wood', (800, 690, 1444, 916), 21, WOOD),
    'piers': ('piers', (522, 140, 1526, 540), 73, RED),
    'under-wall': ('piers', (20, 656, 830, 912), 58, DEEP),
    'boat': ('front', (686, 790, 1518, 976), 27, WOOD),
}


def no_plum(picture):
    """the painted shade runs into plum; this road's shade is umber"""
    pixels = np.asarray(picture).astype(float)
    red, green, blue = pixels[..., 0], pixels[..., 1], pixels[..., 2]
    plum = (blue > green * 0.92) & (red > green + 8) & (red < 190)
    pixels[..., 1] = np.where(plum, green * 0.8 + red * 0.12, green)
    pixels[..., 2] = np.where(plum, np.minimum(blue, pixels[..., 1] * 0.8), blue)

    return Image.fromarray(pixels.round().clip(0, 255).astype(np.uint8))


def without_fallen_beam(gallery):
    """the beam that leans on the last pillar is cut away, the pillar stays whole"""
    pixels = np.asarray(gallery).copy()
    left, top = 836, 60
    for first, last, edge in ((0, 285, 1835), (285, 335, 1851), (335, 560, 1846)):
        pixels[max(first - top, 0) : last - top, edge - left :] = 0

    return Image.fromarray(pixels)


def without_stump(gallery):
    """the broken beam's end reaches over the stump painted beside it"""
    pixels = np.asarray(gallery).copy()
    pixels[440 - 160 :, 631 - 32 :] = 0

    return Image.fromarray(pixels)


def cut(name):
    file, box, height, tone = PIECES[name]
    piece = cleared(Image.open(WAY / f'{file}.png')).crop(box)
    if name == 'gallery-long':
        piece = without_fallen_beam(piece)
    if name == 'gallery-first':
        piece = without_stump(piece)

    piece = graded(no_plum(trimmed(piece)), **tone)
    scale = height / piece.height if height else GALLERY

    return piece, (round(piece.width * scale), round(piece.height * scale))


if __name__ == '__main__':
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else BACKDROPS / 'dress'
    out.mkdir(parents=True, exist_ok=True)
    animals = [name for name, piece in PIECES.items() if piece[0] == 'animals']
    things = [name for name in PIECES if name not in animals]
    made = pixelized('way-pieces', [cut(name) for name in things], COLOURS)
    made += pixelized('way-animals', [cut(name) for name in animals], ANIMAL_COLOURS)
    seen = set()
    for name, picture in zip(things + animals, made):
        picture.save(out / f'way-{name}.png', optimize=True)
        seen |= {colour for _, colour in picture.getcolors(1 << 18) if colour[3]}
        print(name, picture.size)
    print(len(seen), 'colours')
