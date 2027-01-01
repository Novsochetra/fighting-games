"""The lamps of the buried machine, its two masts and its pipe once the Signal Tyrant is beaten: the same pixels of the
finished pieces, each in the unlit metal ink the piece already has for it.

    fx/plat-crown-out.png, fx/plat-mast-out.png, fx/plat-mast-low-out.png, fx/plat-pipe-out.png

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python platform_dark.py
"""
import numpy as np
from PIL import Image

from sd_art import BACKDROPS

UNLIT = {'aaf7fa': '545259', 'a6d5d5': '44434b', '58798a': '37343c'}
LAMPS = {'crown': 'dress/plat-crown', 'mast': 'dress/plat-mast', 'mast-low': 'dress/plat-mast-low', 'pipe': 'plat-temple'}


def put_out(piece):
    was = np.asarray(piece.convert('RGBA'))
    out = np.zeros_like(was)
    for lit, unlit in UNLIT.items():
        out[(was == (*bytes.fromhex(lit), 255)).all(-1)] = (*bytes.fromhex(unlit), 255)

    return Image.fromarray(out)


if __name__ == '__main__':
    for name, file in LAMPS.items():
        out = put_out(Image.open(BACKDROPS / f'{file}.png'))
        if name == 'pipe':
            print('pipe lies at', out.getbbox())
            out = out.crop(out.getbbox())
        out.save(BACKDROPS / f'fx/plat-{name}-out.png', optimize=True)
