"""The Central Platform's sky and far view (the tree tops, the holy hills): `plat-sky.png` and `plat-vista.png`, written to
`assets/backdrops/banteay-srei-dawn/`, or to the folder given.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python platform_far.py [folder]
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

from sd_art import BACKDROPS, MISSION, graded, trimmed
from sd_one_sheet import pixelized
from way_far import CELL, hazed, joined
from way_vista import eased

PLATFORM = MISSION / 'chatgpt/platform'
SKY_COLOURS, COLOURS = 16, 32
SKY_SIZE = (384, 256)
ZONE, FROM = 684, 44
AIR = (220, 230, 224)
HAZE = 0.1
# the far views were painted under a flat sky blue
SKY_BLUE = (190, 228, 251)


def sky():
    whole = Image.open(PLATFORM / 'sky.png').convert('RGBA')

    return pixelized('plat-sky', [(graded(whole, saturation=0.8), SKY_SIZE)], SKY_COLOURS)[0].convert('RGB')


def vista(name):
    picture = Image.open(PLATFORM / f'far-{name}.png').convert('RGBA')
    pixels = np.asarray(hazed(graded(picture, saturation=0.84), AIR, HAZE)).copy()
    blue = np.abs(np.asarray(picture)[..., :3].astype(int) - np.array(SKY_BLUE)).sum(-1) < 24
    pixels[blue] = 0

    return pixels


def far_view():
    whole = joined(*eased(vista('trees'), vista('hills')))
    picture = Image.fromarray(whole[:, FROM * CELL : (FROM + ZONE) * CELL])

    return picture, (picture.width // CELL, picture.height // CELL)


if __name__ == '__main__':
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else BACKDROPS
    out.mkdir(parents=True, exist_ok=True)
    sky().save(out / 'plat-sky.png')

    picture = trimmed(pixelized('plat-far', [far_view()], COLOURS)[0])
    picture.save(out / 'plat-vista.png', optimize=True)
    print('vista', picture.size, len([1 for _, colour in picture.getcolors(1 << 18) if colour[3]]), 'colours')
