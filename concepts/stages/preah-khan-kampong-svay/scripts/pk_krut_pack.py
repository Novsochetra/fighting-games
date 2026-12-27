"""Packs Krut's grid sheet alone, with the repo's own packer, before he is in the game's table.

    ~/flux3-env/bin/python concepts/stages/preah-khan-kampong-svay/scripts/pk_krut_pack.py

tools/pack_enemy_sheets.py reads the frame sizes from enemy-sprites.js and packs every sheet; once
the line for `krut` is in that table the tool itself does the same.
"""

import os
import subprocess
import sys

from PIL import Image

from pk_krut import ROOT, SHEET

sys.path.insert(0, f'{ROOT}/tools')
from pack_enemy_sheets import ATLAS, PACKED, module_text  # noqa: E402
from sheet_packing import pack_sheet  # noqa: E402

ROWS = 14
COLUMNS = 8


def main():
    sheet = Image.open(SHEET)
    size = sheet.width // COLUMNS, sheet.height // ROWS
    atlas, (grid, packed) = pack_sheet(sheet, *size, f'{PACKED}/krut.png')
    picture = Image.open(f'{PACKED}/krut.png')
    picture.save(f'{PACKED}/krut.png', transparency=0, optimize=True)
    path = f'{ATLAS}/krut.js'
    with open(path, 'w') as out:
        out.write(module_text('krut.png', atlas))
    subprocess.run(['npx', 'prettier', '--write', '--log-level', 'warn', path], cwd=ROOT, check=True)
    print('cell', size, 'packed', picture.size, f'{grid * 4 / 2**20:.1f} MB -> {packed * 4 / 2**20:.1f} MB',
          os.path.getsize(f'{PACKED}/krut.png'), 'bytes')


if __name__ == '__main__':
    main()
