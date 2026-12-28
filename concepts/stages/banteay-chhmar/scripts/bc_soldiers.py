"""The three soldiers of the carved wall as grid sheets for the game.

    ~/flux3-env/bin/python concepts/stages/banteay-chhmar/scripts/bc_soldiers.py [spear shield drum]
    ~/flux3-env/bin/python tools/pack_enemy_sheets.py stonespear stoneshield stonedrum

One PNG each in assets/sprites/enemies/, 16 colours at most, a row per strip in the order of ROWS,
which src/data/enemies/wall-sheets.js repeats; cells of 160 by 96, the feet at (72, 92).
"""
import importlib
import sys

import numpy as np
from PIL import Image

from bc_art import GAME
from bc_soldier_board import Board
from bc_soldier_cut import CLEAR
from bc_soldier_frames import SIZE
from bc_soldier_marks import COLOURS

SOLDIERS = ('spear', 'shield', 'drum')
SHEETS = GAME / 'sprites/enemies'


def cells_of(frame):
    return frame.outlined() if isinstance(frame, Board) else frame


def sheet(rows):
    strips = [[cells_of(frame) for frame in make()] for make in rows.values()]
    wide, high = SIZE
    out = np.full((high * len(strips), wide * max(map(len, strips))), CLEAR)
    for row, strip in enumerate(strips):
        for column, cells in enumerate(strip):
            out[row * high : (row + 1) * high, column * wide : (column + 1) * wide] = cells

    return out


def saved(cells, path):
    """Indexed, colour 0 the clear one; a full palette, as the game's tests read 8-bit sheets only."""
    image = Image.fromarray((cells + 1).astype(np.uint8), 'P')
    used = [0, 0, 0] + [channel for colour in COLOURS for channel in colour]
    image.putpalette(used + [0] * (768 - len(used)))
    image.save(path, transparency=0)


def main():
    for name in sys.argv[1:] or SOLDIERS:
        rows = importlib.import_module(f'bc_soldier_{name}').ROWS
        cells = sheet(rows)
        saved(cells, SHEETS / f'stone-{name}.png')
        print(name, cells.shape, {strip: len(make()) for strip, make in rows.items()})


if __name__ == '__main__':
    main()
