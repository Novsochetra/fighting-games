"""The Ap's sheet out of ChatGPT's pictures of her: every strip a row, every frame a cell of 256 x 176, the
middle of her face on one point of all of them.

    python bm_new_ap.py                  # the grid sheet, the packed one, its atlas and a look at it
    python bm_new_ap.py --look <folder>  # only the grid sheet, into a folder

Only her files are written: tools/pack_enemy_sheets.py packs every enemy again, hers looser, and
rewrites the hand-made lines of atlas/index.js.
"""
import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

from bm_ap_pack import pack
from bm_new_ap_inks import COLOURS, rgba
from bm_new_ap_shots import SIZE, chin_of, eyes_of, frame
from bm_new_ap_strips import STRIPS

ROOT = Path(__file__).resolve().parents[4]
GAME = ROOT / 'apps/web/games/steel-and-dust-2'
SHEETS = GAME / 'assets/sprites/enemies'
WRITTEN = ('// written by concepts/stages/beng-mealea/scripts/bm_new_ap.py from ap.png: run it again after changing '
           'the sheet')
# her atlas is longer than one file may be, so the rows from this one on have a file of their own
LATER = 8


def sheet():
    wide, high = SIZE
    grid = np.zeros((high * len(STRIPS), wide * max(map(len, STRIPS.values()))), np.uint8)
    for row, shots in enumerate(STRIPS.values()):
        for column, shot in enumerate(shots):
            grid[row * high : (row + 1) * high, column * wide : (column + 1) * wide] = frame(shot)

    return grid


def indexed(grid):
    image = Image.fromarray(grid, 'P')
    palette = COLOURS.astype(int).ravel().tolist()
    image.putpalette(palette + [0] * (768 - len(palette)))
    image.info['transparency'] = 0

    return image


def written(path, name, values, head=''):
    module = GAME / 'src/data' / path
    module.write_text(f'{head}{WRITTEN}\nexport const {name} = {values if head else json.dumps(values)};\n')
    subprocess.run(['npx', 'prettier', '--write', '--log-level', 'warn', str(module)], cwd=ROOT, check=True)


def packed():
    atlas, pixels = pack(Image.open(SHEETS / 'ap.png'), SIZE, SHEETS / 'packed/ap.png')
    written('enemies/atlas/ap-later.js', 'LATER', atlas[LATER:])
    written('enemies/atlas/ap.js', 'PIECES', f'{json.dumps(atlas[:LATER])[:-1]}, ...LATER]',
            head="import { LATER } from './ap-later.js';\n\n")
    spots()

    return pixels * 4 / 2**20


def spots():
    written('ap-eyes.js', 'AP_EYES', {strip: [eyes_of(shot) for shot in shots] for strip, shots in STRIPS.items()})
    # two numbers a frame, one after the other, as every frame has a chin
    written('ap-chins.js', 'AP_CHINS', {strip: sum(map(chin_of, shots), []) for strip, shots in STRIPS.items()})


def preview(grid):
    """All of it at once, on the blue of the court she is met in."""
    picture = Image.new('RGBA', grid.shape[::-1], (30, 62, 72, 255))
    picture.alpha_composite(Image.fromarray(rgba(grid)))
    picture.convert('RGB').save(ROOT / 'concepts/stages/beng-mealea/sheets/ap.png', optimize=True)


def main():
    look = '--look' in sys.argv
    grid = sheet()
    folder = Path(sys.argv[sys.argv.index('--look') + 1]) if look else SHEETS
    indexed(grid).save(folder / 'ap.png', transparency=0, optimize=True)
    print({name: len(shots) for name, shots in STRIPS.items()}, len(np.unique(grid)) - 1, 'colours')
    if not look:
        preview(grid)
        print(f'{packed():.2f} MB packed')


if __name__ == '__main__':
    main()
