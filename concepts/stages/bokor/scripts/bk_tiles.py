"""The Bokor tile kits (`bk-road`, `bk-heath`, `bk-terrace`, `bk-cellar`, `bk-roof`), cut from the
`bk-tile-…` sheets into the tile drawer's atlas: `kit-<kit>.png`, 128 x 128, 16 x 16 cells at
world pixels, a row of cells a part (laid out as Preah Vihear's, `concepts/stages/preah-vihear/
scripts/tiles.py`):

    0 top x8 (walk line on row 0)            4 under x6, underL, underR
    1 fill x8 (course 1 in 0-3, 2 in 4-7)    5 hang x8 (under an under, on clear)
    2 deep x8 (lower courses)                6 half x4, ledgeL, ledgeM x2, ledgeR
    3 capL, capR, faceL x2, faceR x2, innerL, innerR       7 back x8

Each cell is one whole stone, brick or slab of its sheet (the sheet is scaled so one of them is
16 w: its `pitch`), so the drawer's scattered variants meet on their joints. The light is from the
upper left: a run's left face is lit, its right face in teal shade.
"""
import numpy as np
from PIL import Image

import kit_cells as cells
import kit_paint as paint
import bk_cells
from bk_cut import AIR, array, fold, leaned, no_pink, painting, picture, trimmed
from kit_cells import BLOCK  # noqa: F401  (bk_kits takes it from here)
from ramps import rgb

COLOURS = 48
CLOSING = ['below', 'all', 'all', 'all', 'above', None, 'below', 'all']
OPEN_CELLS = {(6, 0), (6, 1), (6, 2), (6, 3)}
SHADE = '#1e3a40'
LIT = '#c8d8d0'
ROOTS = ['#4a5a44', '#34463e', '#24343a']
# the drawer's options per kit: courses darken from the third down, toward the road's shade
KIT_OPTIONS = {
    'bk-road': {'depthShade': 0.1, 'depthMax': 0.4, 'fillCourses': True},
    'bk-heath': {'depthShade': 0.1, 'depthMax': 0.4},
    'bk-terrace': {'depthShade': 0.1, 'depthMax': 0.4, 'fillCourses': True},
    'bk-cellar': {'depthShade': 0.08, 'depthMax': 0.32},
    'bk-roof': {'depthShade': 0.1, 'depthMax': 0.4, 'fillCourses': True},
}


def atlas_of(rows, air):
    sheet = Image.new('RGBA', (BLOCK * 8, BLOCK * 8))
    for y, row in enumerate(rows):
        if len(row) != 8:
            raise ValueError(f'atlas row {y} has {len(row)} cells')

        for x, cell in enumerate(row):
            mode = None if (y, x) in OPEN_CELLS else CLOSING[y]
            sheet.paste(cells.closed(cell, mode) if mode else cell.convert('RGBA'), (x * BLOCK, y * BLOCK))

    return fold(leaned(no_pink(sheet), air, 0.08), COLOURS)


def texture(name, pitch, count=8, top=0):
    image = cells.scaled(painting(name).convert('RGBA'), pitch)

    return cells.band_cells(image, top, count // 2) + cells.band_cells(image, top + BLOCK, count - count // 2)


def assembled(tops, body, unders, air, edge, back=None):
    # `edge`: the walk line's two colours and the lit faces' edge colour (build spec, "Changes")
    fill, deep = body
    tops = [bk_cells.lit_line(top, edge[:2]) for top in tops]
    halves = [cells.tread(top) for top in tops[:4]]
    ledges = [cells.built_ledge(top, low) for top, low in zip(tops[:4], unders)]
    back = back or cells.shaded(deep, 0.6, SHADE)
    ends = [*bk_cells.caps(tops, edge[2]), *bk_cells.faces(fill, edge[2]), *cells.inner(tops[0])]

    return atlas_of([tops, fill, deep, ends, unders, bk_cells.hangs(len(tops)), halves + ledges, back], air)


def top_cells(name, pitch, lip=0, count=8):
    band, surface = cells.top_band(name, pitch)

    return band, surface, cells.band_cells(band, surface - lip, count)
