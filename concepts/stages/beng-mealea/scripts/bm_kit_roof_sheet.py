"""What a kit painted for its road looks like, for the eye: `../sheets/kit-<name>.png`, the whole of its
road laid by the game's rules over its zone's back wall, a dark figure as tall as a hero here and there,
then two places enlarged, the atlas and the kit's dressing.

    ~/flux3-env/bin/python bm_kit_roof_sheet.py roof pass
"""
import importlib
import sys
from pathlib import Path

import numpy as np
from PIL import Image

import bm_kit_pass_dress
import bm_kit_preview
import bm_kit_roof_dress
from bm_kit_atlas import CELL, HALF
from bm_kit_road import Road
from bm_kit_rules import cell_of
from bm_kits import pictures_of, ramps_of

HERE = Path(__file__).resolve()
SHEETS = HERE.parents[1] / 'sheets'
PLATES = HERE.parents[4] / 'apps/web/games/steel-and-dust-2/assets/backdrops/beng-mealea'
# a zone's back wall and the column of the road it starts at
PLATE = dict(roof=('back-roofs', 0), **{'pass': ('pass-wall', 150)})
AIR = dict(roof=(146, 172, 164, 255), **{'pass': (128, 158, 166, 255)})
DRESSING = dict(roof=bm_kit_roof_dress, **{'pass': bm_kit_pass_dress})
FIGURES = dict(roof=(2, 15, 26, 40, 53, 62, 69, 82), **{'pass': (24, 36, 46, 52, 59, 66, 76, 86)})
# the first column of the road that is ever seen, and the places shown twice as large
SEEN = dict(roof=0, **{'pass': 296})
CLOSE = dict(roof=((196, 96), (1000, 96)), **{'pass': ((850, 20), (1010, 100))})
SCALE, HERO, ROWS, GREY = 3, 30, 27, (70, 74, 84, 255)


def drawn(name):
    """The kit's pictures, the wall and the strip rolled back to the road's own columns."""
    module = importlib.import_module(f'bm_kit_{name}')
    road = Road(name, module.WIDTH)
    pictures = pictures_of(module.kit(), ramps_of(module))
    back = lambda picture: Image.fromarray(np.roll(np.asarray(picture), -road.first, 1))

    return road, {part: picture if part == 'kit' else back(picture) for part, picture in pictures.items()}, module.SHADE


def laid(road, pictures, shade):
    """The road's ground. The game lays a side's right one cell on from its left (strip-rims.js)."""
    first = road.first // CELL
    bm_kit_preview.cell_of = lambda atlas, piece, x, row=0: cell_of(atlas, piece, x + first, row + 2 * (piece == 'r'))
    grid = [''.join('#' if mark else '.' for mark in row[:road.span // CELL]) for row in road.solid[:ROWS]]

    return bm_kit_preview.ground(pictures, shade, grid)


def backed(name, size):
    """The zone's own back wall, every other copy of it turned round, so the sheet shows no seam."""
    plate, left = PLATE[name]
    picture = Image.open(PLATES / f'{plate}.png').convert('RGBA')
    turned = picture.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    out = Image.new('RGBA', size, AIR[name])
    for i, x in enumerate(range(left, size[0], picture.width)):
        copy = turned if i % 2 else picture
        out.paste(copy, (x, 0), copy)

    return out


def scene_of(name, road, ground):
    scene = backed(name, ground.size)
    scene.alpha_composite(ground)
    figure = Image.new('RGBA', (12, HERO), (18, 28, 32, 255))
    for column in FIGURES[name]:
        tops = [edge.y for edge in road.tops() if edge.left <= column * CELL < edge.right]
        scene.alpha_composite(figure, (column * CELL + 2, min(tops) - HERO))

    return scene.crop((SEEN[name], 0, *scene.size))


def close_ups(name, scene, wide):
    """Two places of the scene, each half as wide as the sheet when it is twice as large."""
    size = wide // 4 - 2, 104
    out = Image.new('RGBA', (wide, size[1] * 2), GREY)
    for i, (left, top) in enumerate(CLOSE[name]):
        left -= SEEN[name]
        part = scene.crop((left, top, left + size[0], top + size[1]))
        out.paste(part.resize((size[0] * 2, size[1] * 2), Image.Resampling.NEAREST), (i * (wide // 2 + 4), 0))

    return out


def look(name):
    road, pictures, shade = drawn(name)
    scene = scene_of(name, road, laid(road, pictures, shade))
    half, tall = scene.width // 2 + HALF, scene.height + 8
    out = Image.new('RGBA', (half, 3 * tall + 184), GREY)
    for i, left in enumerate((0, scene.width - half)):
        out.alpha_composite(scene.crop((left, 0, left + half, scene.height)), (0, i * tall))

    out.alpha_composite(close_ups(name, scene, half), (0, 2 * tall))
    out.alpha_composite(pictures['kit'], (0, 3 * tall))
    x = 144
    for piece in DRESSING[name].pictures().values():
        out.alpha_composite(piece, (x, 3 * tall + 48 - piece.height))
        x += piece.width + 10

    return out


if __name__ == '__main__':
    for kit_name in sys.argv[1:] or ('roof', 'pass'):
        sheet = look(kit_name).convert('RGB')
        sheet.resize((sheet.width * SCALE, sheet.height * SCALE), Image.Resampling.NEAREST).save(SHEETS / f'kit-{kit_name}.png')
