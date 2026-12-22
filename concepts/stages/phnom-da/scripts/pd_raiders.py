"""The river raiders' sheets, from ChatGPT's pictures of them in ../chatgpt/: two a raider, six
poses each, the same twelve in the same order for all three.

    ~/flux3-env/bin/python pd_raiders.py [diver] [poler] [oarsman] [--look <folder>]

writes assets/sprites/enemies/<name>.png; `tools/pack_enemy_sheets.py` then packs what the game loads.
A picture painted again drops in under its name: only its numbers below need another look.
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

import pd_raider_inks as ink_tables
from pd_art import GAME, MISSION
from pd_raider_cut import lengthened, poses
from pd_raider_frames import FIGHTING, NAMES, sheet_of
from pd_raider_tables import RAIDERS, STRIPS

SHEETS = GAME / 'sprites/enemies'


def figures(name, table):
    """Every pose by its name, with its picture's scale, the spot its feet stand round and its inks."""
    found = {}
    colours = getattr(ink_tables, name.upper())
    for picture, names in zip(table['pictures'], (NAMES, FIGHTING)):
        drawn = poses(MISSION / f'chatgpt/{name}-{picture["file"]}.png')
        names = [*names, 'loose'] if len(drawn) > len(names) else names
        if len(drawn) != len(names):
            raise SystemExit(f'{name}-{picture["file"]}: found {len(drawn)} figures, not {len(names)}')

        inks = ink_tables.Inks(colours, table['red'], picture.get('loud', 1.0))
        spots = [*picture['spots'], picture['spots'][-1]]
        for pose, figure, spot in zip(names, drawn, spots):
            if pose in table.get('longer', {}):
                figure = lengthened(figure, *table['longer'][pose])

            at = spot if isinstance(spot, tuple) else (spot, picture['floor'])
            found[pose] = (figure, picture['step'], at, inks)

    return found


def indexed(picture, inks):
    """An indexed PNG, its first colour clear, as the packer keeps them."""
    pixels = np.asarray(picture)
    solid = pixels[..., 3] > 0
    out = np.zeros(solid.shape, np.uint8)
    for place, colour in enumerate(inks.colours.astype(int), start=1):
        out[solid & (pixels[..., :3] == colour).all(-1)] = place

    image = Image.fromarray(out, 'P')
    palette = [0, 0, 0, *(int(part) for colour in inks.colours for part in colour)]
    image.putpalette(palette + [0] * (768 - len(palette)))

    return image


def build(name):
    table = RAIDERS[name]
    drawn = figures(name, table)

    return sheet_of(table['make'](drawn), STRIPS[name]), drawn['stance'][-1]


def main():
    names = [name for name in sys.argv[1:] if name in RAIDERS] or list(RAIDERS)
    look = Path(sys.argv[sys.argv.index('--look') + 1]) if '--look' in sys.argv else None
    for name in names:
        sheet, inks = build(name)
        sheet.save(look / f'{name}.png') if look else indexed(sheet, inks).save(
            SHEETS / f'{name}.png', transparency=0, optimize=True)
        print(name, sheet.size)


if __name__ == '__main__':
    main()
