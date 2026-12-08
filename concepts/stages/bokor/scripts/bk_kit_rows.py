"""Bokor's drawn tile rows and the Terrace's hand-placed pieces, written to art/ for bk_kits.py
and bk_dress.py:

- kit-heath-rows, kit-terrace-rows, kit-road-rows: eight 16 px cells (bk_kit_cells.py) a row, the
  fill row over the deeper row under it; kit-cellar-rows has a paved top row over two brick rows,
  lit and darker,
- terr-brick-a, terr-brick-b, terr-brick-c: patches of brick where the Terrace's plaster has
  fallen away, lit below their broken edge and shaded elsewhere,
- terr-blind-arch: a shallow arched recess in the plaster,
- terr-vent-slit: a vent slit with a rust streak under it.

It also writes rows-test.png, terr-test.png and road-test.png, walls laid from the rows (and the
pieces) to view, to the folder it is run from.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bk_kit_rows.py
"""
import math
import random
from pathlib import Path

from PIL import Image

from bk_kit_cells import (
    PLASTER, PLASTER_DARK, PLASTER_LIT, PLASTER_SHADE, RUST, cellar_body, cellar_top, colour, heath_deep, heath_fill,
    mixed, road_cell, terrace_deep, terrace_fill,
)

ART = Path(__file__).resolve().parents[1] / 'art'
BRICKS = [colour('#94482c'), colour('#6e3526'), colour('#a45a3a')]
TERRACE_PIECES = {
    'terr-brick-a.png': (30, 34), 'terr-brick-b.png': (120, 40), 'terr-brick-c.png': (210, 70),
    'terr-blind-arch.png': (70, 28), 'terr-vent-slit.png': (170, 36),
}


def rows_of(rows):
    sheet = Image.new('RGB', (128, 16 * len(rows)))
    for j, row in enumerate(rows):
        for i, cell in enumerate(row):
            sheet.paste(cell, (i * 16, j * 16))

    return sheet


def test_wall(rows, has_top, width=20, height=6):
    # a top row (if the kit has one), a fill row, then deep rows, each cell picked at random
    rng = random.Random(7)
    wall = Image.new('RGB', (width * 16, height * 16))
    for j in range(height):
        row = min(j, 2) if has_top else min(j, 1)
        for i in range(width):
            k = rng.randint(0, 7)
            wall.paste(rows.crop((k * 16, row * 16, k * 16 + 16, row * 16 + 16)), (i * 16, j * 16))

    return wall


def blob(width, height, seed, rough=0.28):
    # an oval whose radius wanders round twelve spokes
    rng = random.Random(seed)
    points = set()
    centre_x, centre_y = (width - 1) / 2, (height - 1) / 2
    spokes = [rng.uniform(1 - rough, 1 + rough * 0.6) for _ in range(12)]
    for y in range(height):
        for x in range(width):
            angle = math.atan2((y - centre_y) / (height / 2), (x - centre_x) / (width / 2))
            distance = math.hypot((x - centre_x) / (width / 2), (y - centre_y) / (height / 2))
            spoke = (angle + math.pi) / (2 * math.pi) * 12
            i = int(spoke) % 12
            share = spoke - int(spoke)
            reach = spokes[i] * (1 - share) + spokes[(i + 1) % 12] * share
            if distance <= reach * 0.92:
                points.add((x, y))

    return points


def brick_patch(width, height, seed):
    image = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    pixels = image.load()
    points = blob(width, height, seed)
    for x, y in points:
        course = y // 3
        mortar = (y % 3 == 2) or ((x + (4 if course % 2 else 0)) % 8 == 7)
        shade = PLASTER_SHADE if mortar else BRICKS[(x // 8 * 3 + course * 5 + seed) % 3]
        # the plaster's shadow on the brick under its edge
        if (x, y - 1) not in points or (x, y - 2) not in points:
            shade = mixed(shade, colour('#4a2620'), 0.45)

        pixels[x, y] = shade + (255,)

    # the plaster's broken edge: lit below, shaded elsewhere
    for x, y in list(points):
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if (x + dx, y + dy) not in points and 0 <= x + dx < width and 0 <= y + dy < height:
                pixels[x + dx, y + dy] = (PLASTER_LIT if dy == 1 else PLASTER_SHADE) + (255,)

    return image


def arch_shade(x, y, width, rng):
    centre = (width - 1) / 2
    from_centre = math.hypot(x - centre, y - 12)
    shade = colour('#9aa897') if rng.random() < 0.85 else colour('#93a190')
    if (y < 12 and from_centre > centre - 3.2) or (y >= 12 and x == 2):
        shade = PLASTER_DARK
    elif (y < 12 and from_centre > centre - 4.4) or (y >= 12 and x == 3):
        shade = PLASTER_SHADE

    if y >= 12 and x == width - 3:
        shade = PLASTER_LIT

    return shade


def blind_arch(width=26, height=36):
    image = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    pixels = image.load()
    rng = random.Random(5)
    centre = (width - 1) / 2
    for y in range(height):
        for x in range(width):
            inside = ((y >= 12 and 2 <= x <= width - 3 and y <= height - 3)
                      or (y < 12 and math.hypot(x - centre, (y - 12)) <= centre - 2 + 0.3))
            if inside:
                pixels[x, y] = arch_shade(x, y, width, rng) + (255,)

    for x in range(1, width - 1):
        pixels[x, height - 2] = PLASTER_LIT + (255,)
        pixels[x, height - 1] = PLASTER_SHADE + (255,)

    return image


def vent_slit():
    image = Image.new('RGBA', (8, 14), (0, 0, 0, 0))
    pixels = image.load()
    for y in range(0, 6):
        pixels[3, y] = colour('#20373f') + (255,)
        pixels[4, y] = colour('#2f4c55') + (255,)
        pixels[2, y] = PLASTER_SHADE + (255,)

    for x in range(1, 7):
        pixels[x, 6] = PLASTER_LIT + (255,)

    for y in range(7, 14):
        pixels[4, y] = mixed(PLASTER[0], RUST, 0.5 if y < 11 else 0.25) + (255,)

    return image


def terrace_pieces():
    return {
        'terr-brick-a.png': brick_patch(26, 16, 11),
        'terr-brick-b.png': brick_patch(16, 22, 23),
        'terr-brick-c.png': brick_patch(34, 12, 37),
        'terr-blind-arch.png': blind_arch(),
        'terr-vent-slit.png': vent_slit(),
    }


def kit_rows():
    return {
        'kit-heath-rows.png': rows_of([[heath_fill(i) for i in range(8)], [heath_deep(i) for i in range(8)]]),
        'kit-terrace-rows.png': rows_of([[terrace_fill(i) for i in range(8)], [terrace_deep(i) for i in range(8)]]),
        'kit-cellar-rows.png': rows_of([[cellar_top(i) for i in range(8)], [cellar_body(i, 0.0) for i in range(8)],
                                        [cellar_body(i, 0.28) for i in range(8)]]),
        'kit-road-rows.png': rows_of([[road_cell(i, 0.0) for i in range(8)], [road_cell(i, 0.22) for i in range(8)]]),
    }


def previews(rows, pieces):
    sheet = Image.new('RGB', (320, 96 * 3 + 8), (0, 0, 0))
    sheet.paste(test_wall(rows['kit-heath-rows.png'], False), (0, 0))
    sheet.paste(test_wall(rows['kit-terrace-rows.png'], False), (0, 100))
    sheet.paste(test_wall(rows['kit-cellar-rows.png'], True), (0, 200))
    sheet.resize((1280, (96 * 3 + 8) * 4), Image.NEAREST).save('rows-test.png')

    terrace = test_wall(rows['kit-terrace-rows.png'], False).convert('RGBA')
    for name, place in TERRACE_PIECES.items():
        terrace.alpha_composite(pieces[name], place)

    terrace.alpha_composite(pieces['terr-blind-arch.png'], (262, 28))
    terrace.convert('RGB').resize((1280, 384), Image.NEAREST).save('terr-test.png')

    road = test_wall(rows['kit-road-rows.png'], False, width=24)
    road.resize((24 * 16 * 3, 96 * 3), Image.NEAREST).save('road-test.png')


def main():
    rows = kit_rows()
    pieces = terrace_pieces()
    for name, image in {**rows, **pieces}.items():
        image.save(ART / name)

    previews(rows, pieces)


if __name__ == '__main__':
    main()
