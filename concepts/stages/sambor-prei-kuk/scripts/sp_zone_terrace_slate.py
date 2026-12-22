"""Turns what is left of the painter's indigo and plum in the Lion Terrace's own pictures, the two lions (their packed
sheets too) and the end door, to the blue-teal slate of its stone (sp_lions_shades.slated). Only the palettes change,
never a pixel, so it may run again at any time:

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_terrace_slate.py
"""
import numpy as np
from PIL import Image

from sp_art import GAME
from sp_lions_shades import slated

LIONS = [f'sprites/enemies/{folder}{name}' for folder in ('', 'packed/') for name in ('singha', 'singha-moss')]
DOORS = [f'sprites/props/doors/sambor-prei-kuk{end}' for end in ('', '-out')]


def main():
    for name in LIONS + DOORS:
        path = GAME / f'{name}.png'
        image = Image.open(path)
        palette = np.array(image.getpalette(), np.uint8).reshape(-1, 3)
        after = slated(palette)
        clear = image.info.get('transparency')
        image.putpalette(after.ravel().tolist())
        image.save(path, optimize=True, bits=8, **({} if clear is None else {'transparency': clear}))
        print(name, int((after != palette).any(axis=1).sum()), 'colours turned')


if __name__ == '__main__':
    main()
