"""Paints the sheets of Sambor Prei Kuk's three raiders and what they throw, out of the paintings
sp-hodman, sp-shorer and sp-hauler and the frames of older raiders:

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_raiders.py

then pack them with sp_raiders_pack.py, never with tools/pack_enemy_sheets.py: that one writes every
old raider's packed sheet anew.
"""
import numpy as np

from sp_raiders_fx import FX as EFFECTS
from sp_raiders_hauler import Hauler
from sp_raiders_hodman import Hodman
from sp_raiders_palette import save_indexed, sheet_of
from sp_raiders_paths import ENEMIES, FX
from sp_raiders_pieces import hauler, hodman, shorer
from sp_raiders_shorer import Shorer


def main():
    shore = shorer()
    raiders = {'hodman': Hodman(hodman(), shore['arm']), 'shorer': Shorer(shore), 'hauler': Hauler(hauler())}
    for name, raider in raiders.items():
        strips = raider.strips()
        save_indexed(sheet_of(strips), ENEMIES / f'{name}.png')
        print(name, raider.size, ', '.join(f'{strip} {len(frames)}' for strip, frames in strips.items()))

    for name, paint in EFFECTS.items():
        save_indexed(paint(), FX / f'{name}.png', 15, kept=np.zeros((0, 3)))


if __name__ == '__main__':
    main()
