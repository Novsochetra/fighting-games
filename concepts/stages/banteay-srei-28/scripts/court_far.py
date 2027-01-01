"""The Courts' sky and far view (the plain over the wall, the green side, the heart of the temple, the plain again):
`court-plate.png` and `court-vista.png`, written to `assets/backdrops/banteay-srei-dawn/`, or to the folder given.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python court_far.py [folder]
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

from sd_art import BACKDROPS, MISSION, graded
from sd_one_sheet import pixelized
from way_far import CELL, SCREEN, hazed, joined
from way_vista import eased, whole_of

COURT = MISSION / 'chatgpt/court'
SKY_COLOURS, COLOURS = 16, 48
SKY_CROP = (0, 30, 448, 246)
AIR = (232, 218, 190)
ORDER = ('plain', 'wood', 'heart', 'plain', 'wood')
ZONE = 1452
# the painter gave the far views a cream sky: these painted rows and all above hold no pale mist
SKY_ROWS = {'plain': 420, 'wood': 700, 'heart': 560}
HAZE = {'plain': 0.18, 'wood': 0.24, 'heart': 0.2}


def sky():
    whole = Image.open(COURT / 'sky.png').convert('RGBA')
    size = SCREEN[0], round(whole.height * SCREEN[0] / whole.width)

    return pixelized('court-plate', [(hazed(graded(whole, saturation=0.7), AIR, 0.16), size)], SKY_COLOURS)[0].crop(SKY_CROP).convert('RGB')


def without_sky(picture, rows):
    pixels = np.asarray(picture.convert('RGBA')).copy()
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))
    pale = (red > 238) & (green > 218) & (blue > 190) & (np.arange(len(pixels))[:, None] < rows)
    pixels[pale] = 0

    return Image.fromarray(pixels)


def vista(name):
    picture = without_sky(Image.open(COURT / f'vista-{name}.png'), SKY_ROWS[name])

    return np.asarray(hazed(graded(picture, saturation=0.8), AIR, HAZE[name]))


def far_view():
    whole = vista(ORDER[0])
    for name in ORDER[1:]:
        whole = joined(*eased(whole, vista(name)))
    picture = Image.fromarray(whole[:, : ZONE * CELL])

    return picture, (picture.width // CELL, picture.height // CELL)


if __name__ == '__main__':
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else BACKDROPS
    out.mkdir(parents=True, exist_ok=True)
    sky().save(out / 'court-plate.png')

    picture = whole_of(pixelized('court-far', [far_view()], COLOURS)[0], 'vista')
    picture.save(out / 'court-vista.png', optimize=True)
    print('vista', picture.size, len([1 for _, colour in picture.getcolors(1 << 18) if colour[3]]), 'colours')
