"""Pack each enemy's grid sheet into a small sheet of its painted pieces, the one the game loads.

    python3 tools/pack_enemy_sheets.py             # every sheet, and the atlas's index
    python3 tools/pack_enemy_sheets.py diver poler # these alone; a new one's two lines in the index
                                                   # are written by hand, as its recoloured copies are

The grid sheets in assets/sprites/enemies/ stay the source the art is drawn in: one row per strip
and one cell per frame, laid out as src/data/enemies/enemy-sprites.js says. Most of a cell is empty
(a boss's cell is as big as its widest move), and the twelve boss sheets took 218 MB once a browser
had unpacked them; tools/sheet_packing.py cuts them down. The packed sheets go to
assets/sprites/enemies/packed/, and src/data/enemies/atlas/<id>.js gets each frame's piece.

Run it again after changing a grid sheet: test/unit/data/enemy-atlas.test.js fails until you do.
"""

import glob
import json
import os
import subprocess
import sys

from PIL import Image

from atlas_halves import fitted
from sheet_bands import pack_bands
from sheet_packing import pack_sheet

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GAME = os.path.join(ROOT, 'apps', 'web', 'games', 'steel-and-dust-2')
SHEETS = os.path.join(GAME, 'assets', 'sprites', 'enemies')
PACKED = os.path.join(SHEETS, 'packed')
ATLAS = os.path.join(GAME, 'src', 'data', 'enemies', 'atlas')
HEADER = '// written by tools/pack_enemy_sheets.py from {}: run it again after changing the sheet\n'
INDEX_HEADER = '// written by tools/pack_enemy_sheets.py: run it again after adding an enemy sheet\n'

# the frame size of each sheet comes from the game's own table, so the two never disagree
READ_SPRITES = """
const { ENEMY_SPRITES } = await import(process.argv[1]);
const sizes = Object.entries(ENEMY_SPRITES).map(([id, s]) => [id, s.file, s.frameWidth, s.frameHeight]);
console.log(JSON.stringify(sizes));
"""
READ_BANDS = """
const { ENEMY_SPRITES } = await import(process.argv[1]);
const bands = Object.entries(ENEMY_SPRITES).filter(([, s]) => s.bands).map(([id, s]) => [id, s.bands]);
console.log(JSON.stringify(Object.fromEntries(bands)));
"""


def read_table(script):
    table = os.path.join(GAME, 'src', 'data', 'enemies', 'enemy-sprites.js')
    output = subprocess.run(
        ['node', '--input-type=module', '-e', script, '--', 'file://' + table],
        check=True, capture_output=True, text=True,
    ).stdout
    return json.loads(output)


def read_sprites():
    return read_table(READ_SPRITES)


def module_text(file, atlas):
    rows = ',\n'.join(
        '  [\n' + ''.join(f'    {json.dumps(f)},\n' for f in row) + '  ]' if row else '  []'
        for row in atlas
    )
    return HEADER.format(file) + f'export const PIECES = [\n{rows},\n];\n'


def frames_text(file, atlas):
    """The same for frames of many pieces: the numbers of each on a line of its own."""
    rows = ',\n'.join('  [\n' + ''.join(f"    '{' '.join(map(str, frame))}',\n" for frame in row) + '  ]' for row in atlas)
    imports = "import { numbersOf } from './numbers-of.js';\n\n"

    return HEADER.format(file) + imports + f'export const PIECES = numbersOf([\n{rows},\n]);\n'


def index_text(ids):
    imports = ''.join(f"import {{ PIECES as {i} }} from './{i}.js';\n" for i in ids)
    return INDEX_HEADER + imports + '\nexport const ENEMY_ATLAS = {\n' + ''.join(
        f'  {i},\n' for i in ids) + '};\n'


def pack(sprite_id, file, frame_width, frame_height, bands=None):
    sheet = Image.open(os.path.join(SHEETS, file))
    layout = (sheet, frame_width, frame_height, os.path.join(PACKED, file))
    atlas, (grid_pixels, packed_pixels) = pack_bands(*layout, bands) if bands else pack_sheet(*layout)
    path = os.path.join(ATLAS, f'{sprite_id}.js')
    with open(path, 'w') as out:
        out.write(frames_text(file, atlas) if bands else fitted(path, module_text(file, atlas)))
    print(f'{file:16s} {grid_pixels * 4 / 2**20:5.1f} MB -> {packed_pixels * 4 / 2**20:4.1f} MB')

    return path, grid_pixels, packed_pixels


def main():
    os.makedirs(PACKED, exist_ok=True)
    os.makedirs(ATLAS, exist_ok=True)
    sprites = read_sprites()
    chosen = [sprite for sprite in sprites if not sys.argv[1:] or sprite[0] in sys.argv[1:]]
    bands = read_table(READ_BANDS)
    packed = [pack(*sprite, bands.get(sprite[0])) for sprite in chosen]
    written = [path for path, *_ in packed]
    written += [more for path in written for more in glob.glob(path.removesuffix('.js') + '-more*.js')]
    if len(chosen) == len(sprites):
        index = os.path.join(ATLAS, 'index.js')
        with open(index, 'w') as out:
            out.write(index_text(sorted(sprite_id for sprite_id, *_ in sprites)))
        written.append(index)
    # the written modules are laid out as the repo's Prettier lays them out, so a check passes
    subprocess.run(['npx', 'prettier', '--write', '--log-level', 'warn', *written], cwd=ROOT, check=True)
    before, after = (sum(sizes) * 4 / 2**20 for sizes in zip(*(sizes for _, *sizes in packed)))
    print(f'unpacked: {before:.0f} MB -> {after:.0f} MB')


if __name__ == '__main__':
    sys.exit(main())
