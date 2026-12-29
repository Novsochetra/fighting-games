"""Ledges of painted rock under the three posts of the plank walk, which stood on the bare face, and a dark back in
the hollow at the cliff's foot. Run last, after pb_poles_over.py and pb_wall_feet.py; the cliff as it was before is
kept in captures/.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pb_cliff_ledges.py
"""
import shutil

import numpy as np
from PIL import Image, ImageDraw, ImageOps

from pb_art import BACKDROPS, MISSION, save

CLIFF = BACKDROPS / 'cliff-face.png'
BEFORE = MISSION / 'captures/cliff-face-before-ledges.png'

# the ledge, its left column and top row, and whether it is turned round
LEDGES = [('wf-ledge', 316, 150, True), ('wf-ledge-vine', 396, 144, False), ('wf-ledge', 355, 157, False)]

# the hollow's rim, just inside the drawn one, and how bright its shadow teeth are at most
RIM = [(451, 204), (455, 180), (465, 162), (480, 152), (493, 153), (503, 162), (513, 175), (520, 188), (522, 204)]
TEETH = 74


def darkened(cliff):
    values = np.asarray(cliff).copy()
    inside = Image.new('1', cliff.size)
    ImageDraw.Draw(inside).polygon(RIM, fill=1)
    light = values[..., :3] @ (0.3, 0.59, 0.11)
    open_air = np.asarray(inside) & (light > TEETH)

    back = np.asarray(Image.open(BACKDROPS / 'pb-deep-back.png').convert('RGBA'))[:cliff.height, :cliff.width]
    back = np.pad(back, ((0, cliff.height - back.shape[0]), (cliff.width - back.shape[1], 0), (0, 0)), 'edge')
    values[open_air] = back[open_air]

    return Image.fromarray(values)


def unrimmed(ledge):
    """The ledge without the dark line round it, which nothing else on the cliff has."""
    values = np.asarray(ledge).copy()
    solid = np.pad(values[..., 3] > 0, 1)
    inner = solid[:-2, 1:-1] & solid[2:, 1:-1] & solid[1:-1, :-2] & solid[1:-1, 2:]
    dark = values[..., :3] @ (0.3, 0.59, 0.11) < 80
    values[dark & ~inner] = 0

    return Image.fromarray(values)


def build():
    if not BEFORE.exists():
        shutil.copy(CLIFF, BEFORE)

    out = darkened(Image.open(BEFORE).convert('RGBA'))
    for name, left, top, turned in LEDGES:
        ledge = unrimmed(Image.open(BACKDROPS / f'dress/{name}.png').convert('RGBA'))
        out.alpha_composite(ImageOps.mirror(ledge) if turned else ledge, (left, top))
    save(out, 'cliff-face.png')


if __name__ == '__main__':
    build()
