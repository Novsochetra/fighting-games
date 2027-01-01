"""Lays the Courts' pictures out for the game, as their design in Pixelize shows them (scene 10): the far view cut to the
screen's height, the old walls and the dug ground behind the way in one long picture, and the things that stand along it.
It draws nothing: it runs the two cutters into a folder of the cache and takes from there what the zone uses.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python court_scene.py
"""
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageOps

from sd_art import BACKDROPS, CACHE, save

HERE = Path(__file__).resolve().parent
MADE = CACHE / 'court'
SCREEN, ZONE = 216, 1452
# rows of the far view that stand over the top of the screen
OVER = 34
# what stands behind the way: left edge, top row, and whether it is turned round
BEHIND = [
    ('pit-back', 500, 156, False), ('pit-back', 520, 156, False), ('pit-back', 1328, 162, False), ('cellar', 554, 144, False),
    ('wall-creeper', 976, 122, False), ('wall-windows', 1222, 110, True),
]
DRESS = [
    'stage-high', 'stage-long', 'gate', 'library', 'hanging-stone', 'props', 'camp', 'dug-heap', 'keeper-monkey',
    'keeper-eagle', 'keeper-lion', 'lintels', 'barricade', 'jar-red', 'incense', 'dish', 'fallen', 'straw-high',
    'straw-middle', 'straw-low', 'fern-small', 'blossoms',
]


def made(name):
    return Image.open(MADE / f'court-{name}.png').convert('RGBA')


def behind():
    long = Image.new('RGBA', (ZONE, SCREEN))
    for name, left, top, turned in BEHIND:
        piece = ImageOps.mirror(made(name)) if turned else made(name)
        seen = piece.crop((0, 0, min(piece.width, ZONE - left), min(piece.height, SCREEN - top)))
        long.alpha_composite(seen, (left, top))

    return long


if __name__ == '__main__':
    MADE.mkdir(parents=True, exist_ok=True)
    for cutter in ('court_far', 'court_pieces'):
        subprocess.run([sys.executable, HERE / f'{cutter}.py', MADE], check=True, capture_output=True)

    save(Image.open(MADE / 'court-plate.png'), 'court-plate.png')
    save(made('vista').crop((0, OVER, ZONE, OVER + SCREEN)), 'court-vista.png')
    save(behind(), 'court-back.png')
    save(made('tree'), 'court-tree.png')
    for name in DRESS:
        save(made(name), f'dress/court-{name}.png')
    print(4, 'layers and', len(DRESS), 'pieces, in', BACKDROPS)
