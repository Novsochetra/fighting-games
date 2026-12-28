"""The two raiders' sheets, from ChatGPT's strips in ../chatgpt/.

    ~/flux3-env/bin/python bc_raiders.py [sawyer] [crater] [--look <folder>]

writes assets/sprites/enemies/<name>.png; `tools/pack_enemy_sheets.py` then packs what the game
loads. A painting is shrunk to the sheet with its lines kept (bc_raider_cut.py).
"""
import sys
from pathlib import Path

from bc_raider_inks import Inks, SAWYER
from bc_raider_sheet import sheet_of
from bc_art import GAME

SHEETS = GAME / 'sprites/enemies'


def main():
    from bc_sawyer import strips as sawyer_strips
    chosen = [name for name in sys.argv[1:] if name in ('sawyer', 'crater')] or ['sawyer', 'crater']
    look = Path(sys.argv[sys.argv.index('--look') + 1]) if '--look' in sys.argv else None
    builds = {'sawyer': lambda: [('sawyer', sawyer_strips(), SAWYER, 5.5)]}
    if 'crater' in chosen:
        from bc_crater import sheets as crater_sheets
        builds['crater'] = crater_sheets
    for name in chosen:
        for sheet_name, strips, table, step in builds[name]():
            inks = Inks(table)
            out = sheet_of(sheet_name, strips, inks, step)
            out.save((look or SHEETS) / f'{sheet_name}.png', transparency=0, optimize=True)
            print(sheet_name, out.size)


if __name__ == '__main__':
    main()
