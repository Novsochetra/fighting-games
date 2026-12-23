"""Beng Mealea's three raiders' sheets, from the pictures of them in ../chatgpt/.

    <python> bm_raiders.py [vaulter] [sawyer] [thornman] [--look <folder>]

writes assets/sprites/enemies/<name>.png, a row a strip and a cell a frame, as src/data/enemies/enemy-sprites.js
lists them; `bm_raider_pack.py` then packs what the game loads. With `--look` they go into that folder.
"""
import sys
from importlib import import_module
from pathlib import Path

import numpy as np
from PIL import Image

from bm_save import GAME

SHEETS = GAME / 'sprites/enemies'
# the rows of each sheet, in the order the game's table names them
ROWS = dict(
    vaulter=('idle', 'walk', 'attack', 'hurt', 'ko', 'vault', 'hop', 'rise'),
    sawyer=('idle', 'walk', 'attack', 'hurt', 'ko', 'saw', 'rise'),
    thornman=('idle', 'walk', 'attack', 'hurt', 'ko', 'fall', 'rise'),
)


def frames_of(name):
    """Every strip's finished pictures by its name. A frame is his layer, or that and the light his weapon leaves."""
    strips = import_module(f'bm_raider_{name}_strips').STRIPS
    stage = import_module(f'bm_raider_{name}_parts').STAGE
    picture = lambda frame: stage.picture(*frame) if isinstance(frame, tuple) else stage.picture(frame)  # noqa: E731

    return {row: [picture(frame) for frame in strips[row]()] for row in ROWS[name]}, stage


def grid_of(strips, size):
    wide, high = size
    sheet = Image.new('RGBA', (wide * max(map(len, strips.values())), high * len(strips)))
    for row, pictures in enumerate(strips.values()):
        for column, picture in enumerate(pictures):
            sheet.paste(picture, (column * wide, row * high))

    return sheet


def indexed(picture, inks):
    """An indexed PNG, its first colour clear, as the packer keeps them."""
    pixels = np.asarray(picture)
    solid = pixels[..., 3] > 0
    out = np.zeros(solid.shape, np.uint8)
    for place, colour in enumerate(inks.colours.astype(int), start=1):
        out[solid & (pixels[..., :3] == colour).all(-1)] = place

    image = Image.fromarray(out)
    palette = [0, 0, 0, *(int(part) for colour in inks.colours for part in colour)]
    image.putpalette(palette + [0] * (768 - len(palette)))

    return image


def main():
    names = [name for name in sys.argv[1:] if name in ROWS] or list(ROWS)
    folder = Path(sys.argv[sys.argv.index('--look') + 1]) if '--look' in sys.argv else SHEETS
    for name in names:
        strips, stage = frames_of(name)
        sheet = indexed(grid_of(strips, stage.size), stage.inks)
        sheet.save(folder / f'{name}.png', transparency=0, optimize=True)
        print(name, sheet.size, f'{len(np.unique(np.asarray(sheet))) - 1} colours')


if __name__ == '__main__':
    main()
