"""The five Bokor kits, each from its zone's sheets (`bk_tiles.py` lays them into the atlas; build
spec 0.6 and the C0 review in its "Changes"). The pitches are how many painting pixels one stone,
slab or brick spans on that sheet, read off the paintings by eye; a fill sheet's pitch sets the size
its bricks or boulders come out at. Caps and faces are cut from each kit's own tops and fill.
"""
from pathlib import Path

import numpy as np
from PIL import Image

import bk_cells
import kit_cells as cells
from bk_cut import AIR, array, keyed, matched, picture
from bk_tiles import BLOCK, assembled, texture, top_cells

# a grass painted yellow-green folds to the hill's wet teal and olive by its own light (the bright
# green is the Moss Shade's alone): the leaves ramp of the build spec
GRASS = np.array([(23, 48, 44), (35, 70, 60), (53, 96, 82), (90, 124, 92), (138, 154, 102)], dtype=float)
# the walk line's two rows and a lit face's edge, per kit
EDGES = {
    'road': ('#bccac6', '#97a8a8', '#97a8a8'),
    'heath': ('#8a9a66', '#356052', '#97a8a8'),
    'terrace': ('#cdd6c4', '#aebbaa', '#aebbaa'),
    'cellar': ('#bccac6', '#97a8a8', '#97a8a8'),
    'roof': ('#d98a4e', '#94482c', '#aebbaa'),
}


def damp_greens(cell):
    values = array(cell)
    red, green, blue = values[..., 0], values[..., 1], values[..., 2]
    leafy = (green > red + 18) & (green > blue + 10) & (values[..., 3] > 0)
    light = (values[..., :3].mean(axis=2) / 255 * len(GRASS) * 1.15).astype(int).clip(0, len(GRASS) - 1)
    values[leafy, :3] = GRASS[light[leafy]]

    return picture(values)


def damp(row):
    return [damp_greens(cell) for cell in row]


def darker(row, factor):
    return cells.shaded(row, factor, '#16272e', 0.2)


def plaster_under(pitch, reference):
    # cut above the black shadow Krea painted under the plaster and weeds
    band = cells.trimmed(cells.scaled(keyed('bk-tile-terrace-under', (0, 200, 1568, 330)), pitch))
    band = matched(band, reference, 0.4)
    under = cells.band_cells(band, band.height - BLOCK, 6)

    return under + [cells.rounded(under[0], 'left'), cells.rounded(under[1], 'right')]


def solid_share(cell):
    return (np.asarray(cell.getchannel('A')) > 0).mean()


def teal_under(row):
    return [bk_cells.toward(cell, '#16272e', 0.55) for cell in row]


def road():
    band, surface, worn = top_cells('bk-tile-road-top', 56)
    _, _, fine = top_cells('bk-tile-road-top-b', 66)
    body = cells.body_of(band, surface)
    tops = [bk_cells.toward(matched(cell, body, 0.5), '#97a8a8', 0.25) for cell in fine[:5] + worn[:3]]
    fill = cells.band_cells(band, surface + 16, 4) + cells.band_cells(band, surface + 32, 4)
    deep = darker([matched(cell, body, 0.6) for cell in texture('bk-tile-rock-fill', 194)], 0.75)
    unders = cells.under_row('bk-tile-road-under', 56, body)
    back = darker(texture('bk-tile-rock-fill', 194), 0.5)

    fill, deep = drawn_rows('kit-road-rows')

    return assembled(damp(tops), (fill, deep), unders, AIR['road'], EDGES['road'], back)


ART = Path(__file__).resolve().parents[1] / 'art'


def drawn_rows(name):
    sheet = Image.open(ART / f'{name}.png').convert('RGBA')

    return [[sheet.crop((x, y, x + BLOCK, y + BLOCK)) for x in range(0, sheet.width, BLOCK)] for y in range(0, sheet.height, BLOCK)]


def heath():
    band, surface, tops = top_cells('bk-tile-heath-top', 112)
    body = cells.body_of(band, surface)
    rock = [matched(cell, body, 0.5) for cell in texture('bk-tile-rock-fill', 120)]
    slabs = cells.band_cells(band, surface + 16, 4, wrap=True)
    big = [matched(cell, body, 0.5) for cell in texture('bk-tile-rock-fill', 60)]
    fill = [bk_cells.calmer(cell, 0.35, lightest='#74878a') for cell in slabs[:3] + big[:3] + rock[:2]]
    unders = cells.under_row('bk-tile-heath-under', 112, body)
    tops = [bk_cells.grass_family(cell if i in (1, 4, 6) else bk_cells.no_lichen(cell)) for i, cell in enumerate(tops)]

    fill, deep = drawn_rows('kit-heath-rows')

    return assembled(tops, (fill, deep), unders, AIR['heath'], EDGES['heath'])


def terrace():
    band, surface, tops = top_cells('bk-tile-terrace-top-b', 132)
    body = cells.body_of(band, surface)
    brick = texture('bk-tile-terrace-fill', 160)
    plaster = [bk_cells.plaster_cell(seed) for seed in range(8)]
    fill = [bk_cells.corniced(cell) for cell in plaster[:4]] + plaster[4:7] + [brick[1]]
    deep = darker(plaster[1:7] + [brick[5], plaster[0]], 0.8)
    under = [bk_cells.corniced(cell.transpose(Image.Transpose.FLIP_TOP_BOTTOM)).transpose(Image.Transpose.FLIP_TOP_BOTTOM) for cell in plaster[:6]]
    unders = under + [cells.rounded(under[0], 'left'), cells.rounded(under[1], 'right')]

    fill, deep = drawn_rows('kit-terrace-rows')

    return assembled(tops, (fill, deep), unders, AIR['terrace'], EDGES['terrace'])


def flagstone_row(band, surface):
    values = array(band)
    for y in range(surface, band.height - BLOCK):
        row = values[y, :, :3]
        green = ((row[:, 1] > row[:, 0] + 18) & (row[:, 1] > row[:, 2])).mean()
        if green < 0.1:
            return y

    return surface


def cellar():
    band, surface, _ = top_cells('bk-tile-cellar-top', 120)
    tops = [bk_cells.flagstone(cell, seed) for seed, cell in enumerate(cells.band_cells(band, flagstone_row(band, surface), 8))]
    body = cells.body_of(band, surface)
    brick = texture('bk-tile-cellar-fill', 200)
    unders = teal_under(cells.under_row('bk-tile-cellar-ceiling', 98, body))
    back = cells.shaded(darker(brick, 0.6), 1.0, '#20373f', 0.25)

    tops, fill, deep = drawn_rows('kit-cellar-rows')
    back = cells.shaded(darker(deep, 0.7), 1.0, '#20373f', 0.25)

    return assembled(tops, (fill, deep), unders, AIR['cellar'], EDGES['cellar'], back)


def roof():
    band, surface, tops = top_cells('bk-tile-roof-top', 124)
    body = cells.body_of(band, surface)
    plaster = texture('bk-tile-terrace-fill', 160)
    cornice = [cell for cell in cells.band_cells(band, surface + 16, 8, wrap=True) if solid_share(cell) > 0.85]
    unders = plaster_under(66, body)
    # under the roof's tiles the hotel's own rendered wall in one tone, so the courses a lift
    # carries under the roof read as one wall and not bands of plaster
    wall = darker([bk_cells.plaster_cell(seed) for seed in range(8)], 0.62)

    return assembled(tops, (wall, wall[::-1]), unders, AIR['roof'], EDGES['roof'])


KITS = {'bk-road': road, 'bk-heath': heath, 'bk-terrace': terrace, 'bk-cellar': cellar, 'bk-roof': roof}


def kits():
    return {name: make() for name, make in KITS.items()}
