"""Krut's sprite sheet, drawn from the Krea pictures by his rig.

    ~/flux3-env/bin/python concepts/stages/preah-khan-kampong-svay/scripts/pk_krut.py

Writes the grid sheet the game packs (a row a strip, a cell a frame), a contact sheet and a moving
preview of each strip in `sheets/`, and prints the strip table with where his parts are. The stone he
ends as is no frame of it: `pk_court_painted_krut.py`.
"""

import json
import os
import subprocess

import numpy as np
from PIL import Image

from pk_krut_pixels import PALETTE, image
from pk_krut_poses import STRIPS
from pk_krut_rig import HIPS, assemble

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(f'{HERE}/../../../..')
SHEET = f'{ROOT}/apps/web/games/steel-and-dust-2/assets/sprites/enemies/krut.png'
VIEWS = os.path.abspath(f'{HERE}/../sheets')
# his soles' line, in pixels under his hips, and the clear air round every frame
GROUND = 76
AIR = 3
TICKS = {'idle': 5, 'walk': 7, 'attack': 5, 'hurt': 5, 'ko': 9, 'windup': 8, 'gale': 4, 'swoop': 5,
         'rise': 6, 'stoop': 4, 'land': 11, 'perch': 13, 'bow': 12, 'ascend': 12}
SCENE = (150, 112, 82)


def frames():
    return {name: [assemble(pose) for pose in poses] for name, poses in STRIPS.items()}


def cell_box(drawn):
    """One box for every frame, with air all round it."""
    painted = np.any([grid > 0 for strip in drawn.values() for grid, _ in strip], axis=0)
    rows, cols = np.nonzero(painted)
    left, top = cols.min() - AIR, rows.min() - AIR
    width, height = cols.max() + 1 + AIR - left, rows.max() + 1 + AIR - top
    return left, top, width + width % 2, height + height % 2


def save_indexed(grid, path):
    picture = Image.fromarray(grid.astype(np.uint8), 'P')
    picture.putpalette(PALETTE.astype(np.uint8).tobytes())
    picture.save(path, transparency=0, optimize=True)


def write_sheet(drawn, box):
    left, top, width, height = box
    longest = max(len(strip) for strip in drawn.values())
    sheet = np.zeros((height * len(drawn), width * longest), int)
    for row, strip in enumerate(drawn.values()):
        for column, (grid, _) in enumerate(strip):
            spot = sheet[row * height:(row + 1) * height, column * width:(column + 1) * width]
            spot[:] = grid[top:top + height, left:left + width]
    save_indexed(sheet, SHEET)
    print('sheet', sheet.shape[::-1], 'cell', (width, height), 'feet', (HIPS[0] - left, ground(top)),
          'colours', len(np.unique(sheet)) - 1)


def ground(top):
    return HIPS[1] + GROUND - top


def bounds(grid):
    rows, cols = np.nonzero(grid)
    return [int(v) for v in (cols.min() - HIPS[0], rows.min() - HIPS[1] - GROUND,
                             cols.max() + 1 - HIPS[0], rows.max() + 1 - HIPS[1] - GROUND)]


def describe(drawn):
    """For each frame its painted box and marks, in sheet pixels from the point on the ground."""
    table = {}
    for name, strip in drawn.items():
        table[name] = [{'box': bounds(grid), **{k: (x, y - GROUND) for k, (x, y) in marks.items()}}
                       for grid, marks in strip]
    return table


def on_scene(grid, box, zoom):
    left, top, width, height = box
    cut = image(grid[top:top + height, left:left + width])
    ground_line = Image.new('RGBA', cut.size, SCENE + (255,))
    ground_line.paste((96, 66, 52, 255), (0, ground(top), width, height))
    ground_line.alpha_composite(cut)
    return ground_line.convert('RGB').resize((width * zoom, height * zoom), 0)


def views(drawn, box):
    os.makedirs(VIEWS, exist_ok=True)
    _, _, width, height = box
    longest = max(len(strip) for strip in drawn.values())
    contact = Image.new('RGB', (width * longest, height * len(drawn)), SCENE)
    for row, (name, strip) in enumerate(drawn.items()):
        shown = [on_scene(grid, box, 1) for grid, _ in strip]
        for column, picture in enumerate(shown):
            contact.paste(picture, (column * width, row * height))
        large = [on_scene(grid, box, 2) for grid, _ in strip]
        large[0].save(f'{VIEWS}/krut-{name}.gif', save_all=True, append_images=large[1:], loop=0,
                      duration=round(TICKS[name] * 1000 / 60), disposal=1)
    contact.save(f'{VIEWS}/krut-contact.png')


def main():
    drawn = frames()
    box = cell_box(drawn)
    write_sheet(drawn, box)
    views(drawn, box)
    table = describe(drawn)
    path = f'{VIEWS}/krut-table.json'
    with open(path, 'w') as out:
        json.dump(table, out)
    subprocess.run(['npx', 'prettier', '--write', '--log-level', 'warn', path], cwd=ROOT, check=True)
    print(', '.join(f'{name} {len(strip)}' for name, strip in drawn.items()))
    for name, rows in table.items():
        print(name, 'low', [row['box'][3] for row in rows], 'size',
              [(row['box'][2] - row['box'][0], row['box'][3] - row['box'][1]) for row in rows])


if __name__ == '__main__':
    main()
