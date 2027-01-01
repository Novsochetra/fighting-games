"""Lays the Central Platform's pictures out for the game, as their design in Pixelize shows them (scene 12): the sky, the far
tree tops and holy hills, the temple behind the way in one long picture, the old ground behind the dig in another, and the
things that stand along it. It draws nothing: it runs the two cutters into a folder of the cache and takes from there what the
zone uses.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python platform_scene.py
"""
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageOps

from sd_art import BACKDROPS, CACHE, save

HERE = Path(__file__).resolve().parent
MADE = CACHE / 'plat'
SCREEN, DESIGN, VIEW = 216, 684, 448
# rows of the sky that stand over the top of the screen
OVER = 20
# the far view goes on past both its ends, turned round
TURNED = {'left': 176, 'right': 120}
VISTA_TOP = 35
# what stands behind the way: left edge and the row under its foot
TEMPLE = [
    ('terrace', 160, 170), ('low-hall', 160, 138), ('paving', 352, 140), ('tower-side', 370, 132), ('tower-side', 527, 132),
    ('tower-great', 437, 134), ('cable', 356, 135),
]
DRESS = [
    'slab', 'torn-slabs', 'keeper-monkey', 'keeper-eagle', 'crown', 'mast', 'mast-low', 'cotton-a', 'cotton-b', 'straw-high', 'straw-middle',
    'straw-low', 'basin', 'dish',
]


def made(name):
    return Image.open(MADE / f'plat-{name}.png').convert('RGBA')


def sky():
    whole = made('sky').crop((0, OVER, 384, OVER + SCREEN))
    out = Image.new('RGBA', (VIEW, SCREEN))
    out.paste(whole, (0, 0))
    out.paste(ImageOps.mirror(whole), (384, 0))

    return out.convert('RGB')


def vista():
    whole = made('vista')
    left, right = TURNED['left'], TURNED['right']
    turned = ImageOps.mirror(whole)
    out = Image.new('RGBA', (left + whole.width + right, SCREEN))
    out.paste(turned.crop((turned.width - left, 0, turned.width, turned.height)), (0, VISTA_TOP))
    out.paste(whole, (left, VISTA_TOP))
    out.paste(turned.crop((0, 0, right, turned.height)), (left + whole.width, VISTA_TOP))

    return out


def temple():
    out = Image.new('RGBA', (DESIGN, SCREEN))
    for name, left, foot in TEMPLE:
        piece = made(name)
        out.alpha_composite(piece, (left, foot - piece.height))

    return out


if __name__ == '__main__':
    MADE.mkdir(parents=True, exist_ok=True)
    for cutter in ('platform_far', 'platform_pieces'):
        subprocess.run([sys.executable, HERE / f'{cutter}.py', MADE], check=True, capture_output=True)

    save(sky(), 'plat-plate.png')
    save(vista(), 'plat-vista.png')
    save(temple(), 'plat-temple.png')
    save(made('kapok'), 'plat-kapok.png')
    save(made('pit'), 'plat-pit.png')
    for name in DRESS:
        save(made(name), f'dress/plat-{name}.png')
    print(5, 'layers and', len(DRESS), 'pieces, in', BACKDROPS)
