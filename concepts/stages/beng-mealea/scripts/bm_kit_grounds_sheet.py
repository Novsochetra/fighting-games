"""What a kit looks like, for the eye: `../sheets/kit-<name>.png`. First its own road as the game lays it, row
by row, over its zone's plate, with a dark figure as tall as a hero; then its picture round that road, the atlas,
the strip that hangs, and its loose dressing.

    python bm_kit_grounds_sheet.py bank cause deck rubble heap
"""
import importlib
import sys

import numpy as np
from PIL import Image

from bm_kit_atlas import CELL, HALF
from bm_kit_grounds_look import laid, stretches
from bm_kits import pictures_of, ramps_of
from bm_save import BACKDROPS, SPARE, drawn_as, home_of

SHEETS, DRESS = SPARE.parent, 'backdrops/beng-mealea/dress'
MOAT, FIELD, HEAP = ('moat-sky', 'moat-far', 'moat-shore'), ('field-air', 'field-far', 'field-thicket'), ('heap-sky', 'heap-far')
PLATES = dict(bank=MOAT, cause=MOAT, deck=FIELD, rubble=FIELD, heap=HEAP)
DRESSING = dict(bank='moat-kit-[sc][hl][ao]*', cause='moat-kit-[cdmt]*', deck='field-kit-[bp][ao][us][lt]*', rubble='field-kit-[flrb]*', heap='heap-kit-*')
SCALE, ACROSS, TALL, GREY, HERO = 2, 832, 216, (70, 74, 84, 255), 30
# a stretch longer than a row goes on in the next one
FROM = 64


def plate_of(name):
    """The zone's own far layers, each on the screen's foot."""
    out = Image.new('RGBA', (ACROSS, TALL), GREY)
    for layer in PLATES[name]:
        plate = Image.open(home_of(BACKDROPS / f'{layer}.png')).convert('RGBA')
        for x in range(0, ACROSS, plate.width):
            out.alpha_composite(plate.crop((0, 0, min(plate.width, ACROSS - x), plate.height)), (x, TALL - plate.height))

    return out


def rows_of(name, pictures):
    """The stretches one after the other, broken into rows of the sheet."""
    parts = [(laid(pictures, *one), one) for one in stretches(name)]
    out, x = [plate_of(name)], 0
    for part, (_, rows) in parts:
        for left in range(0, part.width, ACROSS):
            piece = part.crop((left, 0, min(part.width, left + ACROSS), TALL))
            if x and x + piece.width > ACROSS:
                out.append(plate_of(name))
                x = 0

            out[-1].alpha_composite(piece, (x, 0))
            figure(out[-1], x, rows, left // CELL)
            x += piece.width + CELL

    return [row.crop((0, FROM, ACROSS, TALL)) for row in out]


def figure(row, x, rows, first):
    """A hero stands on the third block of a piece."""
    column = first + 4
    if column < len(rows[0]) - 1:
        foot = next(i for i, line in enumerate(rows) if line[column] == '#' and i > 2) * HALF
        row.alpha_composite(Image.new('RGBA', (12, HERO), (18, 28, 32, 255)), (x + (column - first - 1) * CELL + 2, foot - HERO))


def shelf(pictures, width):
    """Small things side by side, on one foot, as many rows as it takes."""
    rows, x = [[]], 0
    for picture in pictures:
        if x + picture.width > width:
            rows.append([])
            x = 0

        rows[-1].append((picture, x))
        x += picture.width + 8

    tall = [max(picture.height for picture, _ in row) + 6 for row in rows if row]
    out, top = Image.new('RGBA', (width, sum(tall))), 0
    for row, high in zip(rows, tall):
        for picture, left in row:
            out.alpha_composite(picture, (left, top + high - 6 - picture.height))

        top += high

    return out


def round_the_road(name, wall):
    """The picture where the road is, down to its last row: the rest of it is never seen."""
    pixels = np.asarray(wall)
    parts = [pixels[112:][:, ((one[0] + 1) * CELL + np.arange((len(one[1][0]) - 2) * CELL)) % pixels.shape[1]] for one in stretches(name)]

    return Image.fromarray(np.concatenate(parts, 1))


def folded(picture):
    return [picture.crop((x, 0, min(picture.width, x + ACROSS), picture.height)) for x in range(0, picture.width, ACROSS)]


def look(name):
    module = importlib.import_module(f'bm_kit_{name}')
    pictures = pictures_of(module.kit(), ramps_of(module))
    pieces = [Image.open(path).convert('RGBA') for path in drawn_as(f'{DRESS}/{DRESSING[name]}.png')]
    walls = folded(round_the_road(name, pictures['fill']))
    parts = [*rows_of(name, pictures), *walls, *folded(pictures['fringe']), shelf([pictures['kit'], *pieces], ACROSS)]

    out = Image.new('RGBA', (ACROSS, sum(part.height + 8 for part in parts)), GREY)
    top = 0
    for part in parts:
        out.alpha_composite(part, (0, top))
        top += part.height + 8

    return out


if __name__ == '__main__':
    for kit in sys.argv[1:] or PLATES:
        sheet = look(kit).convert('RGB')
        sheet.resize((sheet.width * SCALE, sheet.height * SCALE), Image.Resampling.NEAREST).save(SHEETS / f'kit-{kit}.png')
        print(kit, np.array(sheet.size) * SCALE)
