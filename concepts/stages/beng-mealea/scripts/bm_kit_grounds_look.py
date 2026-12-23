"""A look at a kit on its own road: every stretch of it as the game lays it, over its zone's plate.

    python bm_kit_grounds_look.py rubble OUT.png --scale 3 [--from 2880 --to 3300]
"""
import argparse
import importlib

import numpy as np
from PIL import Image

import bm_kit_preview
from bm_kit_atlas import CELL, HALF
from bm_kit_grounds import laid_of
from bm_kit_rules import cell_of

ACROSS = 4


def turned_cell(atlas, piece, x, first=0):
    """The game lays a side's right one cell on from its left (strip-rims.js)."""
    return cell_of(atlas, piece, x, first + 2 * (piece == 'r'))


def laid(pictures, first, rows):
    """A stretch of ground from its first world column on, laid by the preview's rules."""
    bm_kit_preview.cell_of = turned_cell
    before = first % ACROSS
    grid = ['.' * before + row for row in rows]
    by = (first - before) * CELL
    rolled = {
        part: Image.fromarray(np.roll(np.asarray(picture), -by * (part != 'kit'), 1)) for part, picture in pictures.items()
    }
    height = rolled['fill'].height
    if height != len(grid) * HALF:
        raise ValueError('the wall is not as tall as the world')

    ground = bm_kit_preview.ground(rolled, (0, 0, 0), grid, depth=0)

    # its neighbours' columns are only there to say where it ends
    return ground.crop(((before + 1) * CELL, 0, (len(grid[0]) - 1) * CELL, height))


def stretches(kit):
    """Every stretch as its first column, with its neighbour's, and its rows, from where its ground begins."""
    out = []
    for one in laid_of(kit):
        bare = min(row[1:].find('#') for row in one['rows'] if '#' in row[1:])
        out.append((one['first'] - 1 + bare, [row[bare:] for row in one['rows']]))

    return out


def scene(pictures, kit, back):
    """All the stretches of a kit side by side, a column of air between them."""
    parts = [laid(pictures, *one) for one in stretches(kit)]
    out = Image.new('RGBA', (sum(part.width + CELL for part in parts), 216), back)
    x = 0
    for part in parts:
        out.alpha_composite(part, (x, 0))
        x += part.width + CELL

    return out


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('kit')
    parser.add_argument('out')
    parser.add_argument('--scale', type=int, default=3)
    parser.add_argument('--box', type=lambda text: tuple(map(int, text.split(','))))
    args = parser.parse_args()
    from bm_kits import pictures_of, ramps_of

    module = importlib.import_module(f'bm_kit_{args.kit}')
    made = pictures_of(module.kit(), ramps_of(module))
    picture = scene(made, args.kit, (110, 140, 140, 255))
    picture = picture.crop(args.box) if args.box else picture
    picture.resize((picture.width * args.scale, picture.height * args.scale), 0).save(args.out)
