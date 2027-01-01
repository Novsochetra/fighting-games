"""The drowned hall's back wall (the fall of light, the deep row, the root wall), its ceiling and its water: `hall-back.png`,
`hall-ceiling.png`, `hall-ceiling-hole.png`, `hall-water.png`, written to `assets/backdrops/banteay-srei-dawn/`, or to the folder
given.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python hall_far.py [folder]
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

from sd_art import BACKDROPS, MISSION, cleared, graded, trimmed
from sd_one_sheet import pixelized
from way_far import CELL, hazed, joined
from way_vista import eased

HALL = MISSION / 'chatgpt/hall'
BACK_COLOURS, NEAR_COLOURS = 48, 30
AIR = (168, 186, 176)
HAZE = 0.12
ZONE = 1068
# the painted row the water begins on in each view, and the one all are brought to
WATER_AT = {'light': 808, 'deep': 792, 'roots': 860}
LEVEL = 800
WATER_ROWS, WATER_SIZE = (388, 564), (384, 24)
CEILING = {'multiply': (0.86, 0.94, 0.94), 'saturation': 0.72}
WATER = {'multiply': (1.25, 1.12, 1.08), 'saturation': 0.62}


def view(name):
    picture = Image.open(HALL / f'back-{name}.png').convert('RGBA')
    down = round((LEVEL - WATER_AT[name]) / CELL) * CELL
    placed = picture.copy()
    placed.paste(picture, (0, down))

    return np.asarray(hazed(graded(placed, saturation=0.86), AIR, HAZE))


def back():
    whole = view('light')
    for name in ('deep', 'roots'):
        whole = joined(*eased(whole, view(name)))
    picture = Image.fromarray(whole[:, : ZONE * CELL])

    return picture, (picture.width // CELL, picture.height // CELL)


def ceiling(name):
    picture = graded(cleared(Image.open(HALL / f'{name}.png')), **CEILING)

    return picture, (picture.width // CELL, picture.height // CELL)


def water():
    band = Image.open(HALL / 'water.png').convert('RGB').crop((0, WATER_ROWS[0], 1536, WATER_ROWS[1]))

    return graded(cleared(band), **WATER), WATER_SIZE


if __name__ == '__main__':
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else BACKDROPS
    out.mkdir(parents=True, exist_ok=True)
    wall = pixelized('hall-back', [back()], BACK_COLOURS)[0]
    wall.save(out / 'hall-back.png', optimize=True)
    print('back', wall.size)

    names = ['ceiling', 'ceiling-hole', 'water']
    parts = [ceiling('ceiling'), ceiling('ceiling-hole'), water()]
    for name, picture in zip(names, pixelized('hall-near', parts, NEAR_COLOURS)):
        picture = picture if name == 'water' else picture.crop((0, 0, picture.width, trimmed(picture).height))
        picture.save(out / f'hall-{name}.png', optimize=True)
        print(name, picture.size)
