"""Lays the Moat's pictures out for the game, as its design in Pixelize shows them (scene 9): the far view cut to the
screen's height, the lily leaves in one long picture before the water, and the things that stand along the way.
It draws nothing: it runs the two cutters into a folder of the cache and takes from there what the zone uses.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python moat_scene.py
"""
import subprocess
import sys
from pathlib import Path

from PIL import Image

from sd_art import BACKDROPS, CACHE, save

HERE = Path(__file__).resolve().parent
MADE = CACHE / 'moat'
SCREEN, ZONE = 216, 1452
# rows of the far view that stand over the top of the screen
OVER = 30
LANDING = 262
# the leaves that lie on the near water: each one's left edge and the row its foot is on
WATER_PLANTS = [
    ('lily-one', 0, 206), ('lily-two', 330, 208), ('lily-four', 468, 212), ('lily-three', 640, 209), ('lily-two', 980, 212),
    ('lily-four', 1130, 208),
]
DRESS = [
    'wall', 'hut', 'tree', 'crane', 'hoist-floor', 'bridge-long', 'bridge-short', 'jetty', 'pier', 'dugout', 'raft', 'long-boat',
    'basket', 'trap', 'trap-lying', 'turtle', 'mooring', 'reeds-tall', 'reeds-low', 'lotus-wide', 'lotus-one', 'lotus-pod',
]


def made(name):
    return Image.open(MADE / f'moat-{name}.png').convert('RGBA')


def water():
    """the painted near water behind the pieces, over the whole height of the screen"""
    subprocess.run([sys.executable, HERE / 'moat_mirror.py', MADE / 'moat-front.png', MADE], check=True, capture_output=True)
    band = made('water-back')
    whole = Image.new('RGBA', (ZONE, SCREEN))
    whole.paste(band, (0, SCREEN - band.height))

    return whole


def front():
    long = Image.new('RGBA', (ZONE, SCREEN))
    for name, left, foot in WATER_PLANTS:
        plant = made(name)
        long.alpha_composite(plant, (left, foot - plant.height))

    return long


if __name__ == '__main__':
    MADE.mkdir(parents=True, exist_ok=True)
    for cutter in ('moat_far', 'moat_pieces'):
        subprocess.run([sys.executable, HERE / f'{cutter}.py', MADE], check=True, capture_output=True)

    front().save(MADE / 'moat-front.png')
    save(Image.open(MADE / 'moat-plate.png'), 'moat-plate.png')
    save(made('vista').crop((0, OVER, ZONE, OVER + SCREEN)), 'moat-vista.png')
    near = water()
    save(near, 'moat-water.png')
    # and where the Causeway's landing goes down into it
    save(near.crop((0, 0, LANDING, SCREEN)), 'way-water.png')
    save(front(), 'moat-front.png')
    for name in DRESS:
        save(made(name), f'dress/moat-{name}.png')
    print(5, 'layers and', len(DRESS), 'pieces, in', BACKDROPS)
