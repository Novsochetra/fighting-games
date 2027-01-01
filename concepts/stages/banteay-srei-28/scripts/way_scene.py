"""Lays the Causeway's pictures out for the game, as its design in Pixelize shows them (scene 8): the far view and the
middle trees cut to the screen's height, the ferns in one long picture before the road, and the things that stand along it.
It draws nothing: it runs the four cutters into a folder of the cache and takes from there what the zone uses.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python way_scene.py
"""
import subprocess
import sys
from pathlib import Path

from PIL import Image

from sd_art import BACKDROPS, CACHE, save

HERE = Path(__file__).resolve().parent
MADE = CACHE / 'way'
SCREEN = 216
# rows of a picture that stand over the top of the screen
OVER = {'vista': 40, 'mid-tall': 10}
LAYERS = ['plate', 'vista', 'mid-tall', 'mid-rain', 'tree']
# the ferns before the road: left edge and top row in the picture, and whether it is turned round
FERNS = [(0, 192, False), (789, 196, False), (1454, 194, True)]
FRONT = 1572
DRESS = [
    'under-wall', 'piers', 'gate', 'gallery-first', 'gallery-stump', 'gallery-long', 'wall-window', 'stage', 'store', 'fire',
    'sledge', 'bud-fallen', 'jar', 'heap', 'lamp', 'straw-high', 'straw-middle', 'straw-low', 'post-whole', 'post-leaning',
    'post-headless', 'post-cracked', 'post-sunk', 'post-cloth', 'boat',
]


def made(name):
    return Image.open(MADE / f'way-{name}.png')


def front():
    fern = made('fern').convert('RGBA')
    long = Image.new('RGBA', (FRONT, SCREEN))
    for left, top, turned in FERNS:
        piece = fern.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if turned else fern
        long.paste(piece, (left, top))

    return long


if __name__ == '__main__':
    for cutter in ('way_far', 'way_vista', 'way_pieces'):
        subprocess.run([sys.executable, HERE / f'{cutter}.py', MADE], check=True, capture_output=True)

    for name in LAYERS:
        picture = made(name)
        over = OVER.get(name, 0)
        save(picture.crop((0, over, picture.width, min(picture.height, over + SCREEN))), f'way-{name}.png')
    save(front(), 'way-front.png')

    for name in DRESS:
        save(made(name), f'dress/way-{name}.png')
    print(len(LAYERS) + 1, 'layers and', len(DRESS), 'pieces, in', BACKDROPS)
