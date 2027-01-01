"""The Moat's sky, its far view (the shore, the shady shore, the temple across the water, the shore again) and its near water:
`moat-plate.png`, `moat-vista.png` and `moat-water.png`, written to `assets/backdrops/banteay-srei-dawn/`, or to the folder given.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python moat_far.py [folder]
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

from sd_art import BACKDROPS, MISSION, graded
from sd_one_sheet import pixelized
from way_far import CELL, SCREEN, hazed, joined
from way_vista import eased, whole_of, without_pink

MOAT = MISSION / 'chatgpt/moat'
SKY_COLOURS, COLOURS = 14, 48
SKY_CROP = (0, 20, 448, 236)
AIR = (226, 212, 176)
CREAM = (244, 236, 208)
ORDER = ('shore', 'shade', 'temple', 'shore', 'shore')
ZONE = 1452
# the painted row each far shore's water begins on, and the one all are brought to
WATER_AT = {'shore': 728, 'shade': 728, 'temple': 684}
SHORE = 728
# the forest was painted with a straight edge at both sides
INSIDE = {'shade': (96, 1436)}
HAZE = {'shore': 0.2, 'shade': 0.16, 'temple': 0.17}
# rows of the water's painting that lie before the far view, and its size in the game
WATER_ROWS = (250, 506)
WATER_SIZE = (384, 64)
WATER = {'multiply': (1.22, 1.18, 1.12), 'saturation': 0.74}


def sky():
    whole = Image.open(MOAT / 'sky.png').convert('RGBA')
    size = SCREEN[0], round(whole.height * SCREEN[0] / whole.width)

    return pixelized('moat-plate', [(hazed(graded(whole, saturation=0.78), AIR, 0.12), size)], SKY_COLOURS)[0].crop(SKY_CROP).convert('RGB')


def with_cream_light(picture):
    """the sun's bands took the backdrop's pink on where they cross it: they are the light's own cream"""
    pixels = np.asarray(picture).copy()
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))
    pixels[(red > 226) & (red - green > 32) & (blue > 146) & (pixels[..., 3] > 0), :3] = CREAM

    return Image.fromarray(pixels)


def vista(name):
    picture = without_pink(Image.open(MOAT / f'vista-{name}.png'))
    if name == 'shade':
        picture = with_cream_light(picture)

    left, right = INSIDE.get(name, (0, picture.width))
    down = round((SHORE - WATER_AT[name]) / CELL) * CELL
    placed = Image.new('RGBA', (right - left, picture.height))
    placed.paste(picture.crop((left, 0, right, picture.height - down)), (0, down))

    return np.asarray(hazed(graded(placed, saturation=0.82), AIR, HAZE[name]))


def far_view():
    whole = vista(ORDER[0])
    for name in ORDER[1:]:
        whole = joined(*eased(whole, vista(name)))
    picture = Image.fromarray(whole[:, : ZONE * CELL])

    return picture, (picture.width // CELL, picture.height // CELL)


def water():
    whole = Image.open(MOAT / 'water.png').convert('RGBA')
    band = whole.crop((0, WATER_ROWS[0], whole.width, WATER_ROWS[1]))

    return graded(band, **WATER), WATER_SIZE


if __name__ == '__main__':
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else BACKDROPS
    sky().save(out / 'moat-plate.png')

    seen = set()
    for name, picture in zip(['vista', 'water'], pixelized('moat-far', [far_view(), water()], COLOURS)):
        picture = whole_of(picture, 'vista')
        picture.save(out / f'moat-{name}.png', optimize=True)
        seen |= {colour for _, colour in picture.getcolors(1 << 18) if colour[3]}
        print(name, picture.size)
    print(len(seen), 'colours')
