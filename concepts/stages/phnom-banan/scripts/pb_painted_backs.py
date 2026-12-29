"""The walls at the back of hollows and halls, from the same paintings as the ground before them (chatgpt/ground), quieter
and darker, so that a fight in front of them is easy to see. The user's Pixelize makes the pixels and the colours.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pb_painted_backs.py
"""
import numpy as np
from PIL import Image

from pb_art import save
from pb_one_sheet import pixelized
from pb_painted_parts import GROUND, SCALE, looped, quieter

COLOURS = 20
# the painting, the share of grey and of light left, and the size
TILED = {
    'pb-bank-back': ('bank-wall', (0.35, 0.72), (384, 208)),
    'pb-stair-back': ('stair-wall-2', (0.5, 0.62), (384, 208)),
    'pb-shrine-back': ('shrine-wall-2', (0.4, 0.72), (384, 224)),
    'pb-deep-back': ('deep-wall', (0.2, 0.9), (384, 224)),
}
# where in the painting, on the game's pixels, a wall fitted to one hollow is cut out
FITTED = {
    'pb-shore-cave': ('bank-wall', (0.2, 0.62), (128, 72), (200, 100)),
    'pb-shore-den': ('bank-wall', (0.2, 0.62), (128, 72), (20, 150)),
    'pb-shore-culvert': ('bank-wall', (0.2, 0.62), (144, 78), (226, 160)),
    'st-cellar-back': ('stair-wall-2', (0.5, 0.26), (88, 88), (120, 60)),
}
# grass along the painting's head belongs to a top
HEAD = 64


def cut(wall, quiet, size, at=None):
    painted = Image.open(GROUND / f'{wall}.png').convert('RGBA')
    left, top = at or (0, HEAD // SCALE if wall == 'bank-wall' else 0)
    wide = size[0] if at else painted.width // SCALE
    box = [edge * SCALE for edge in (left, top, left + wide, top + size[1])]

    return quieter(painted.crop(box), *quiet), (wide, size[1])


def build():
    for name, (wall, quiet, size) in TILED.items():
        part = np.asarray(pixelized(name, [cut(wall, quiet, size)], COLOURS)[0])
        save(Image.fromarray(looped(part, size[0])), f'{name}.png')
    for name, spec in FITTED.items():
        save(pixelized(name, [cut(*spec)], COLOURS)[0], f'{name}.png')


if __name__ == '__main__':
    build()
