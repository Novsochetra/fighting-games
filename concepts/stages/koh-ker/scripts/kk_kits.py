"""The Koh Ker tile kits (`kk-road`, `kk-moat`, `kk-tier`, `kk-top`), cut from the batch 1 sheets
(`kk-tile-…`) into the tile drawer's atlas: `kit-<kit>.png`, 128 x 128, 16 x 16 cells at world
pixels, a row of cells a part (the same rows as Preah Vihear's, tiles.py there):

    0 top x8 (walk line on row 0, the lip's grass in its first rows)   4 under x6, underL, underR
    1 fill x8                                                          5 hang x8
    2 deep x8                                                          6 half x4, ledgeL, ledgeM x2, ledgeR
    3 capL, capR, faceL x2, faceR x2, innerL, innerR                   7 back x8

Each kit is one material (build spec 0.5): the sheet in bold there is the kit's truth and every
other sheet is moved onto its ramps. The light is from the LEFT: a left cap and face are lit, a
right cap and face in teal shade. Caps are the kit's own tops and faces its own fill, their outer
columns lit or shaded, so the lip runs unbroken to the corner (kit review round 1).
"""
import numpy as np
from PIL import Image

import kit_cells as cells
from kit_cells import BLOCK
from kk_cut import array, fold, matched, picture
from ramps import ramp, rgb, to_colours, to_ramp, toward_ramps

COLOURS = 48
CLOSING = ['below', 'all', 'all', 'all', 'above', None, 'below', 'all']
OPEN_CELLS = {(6, 0), (6, 1), (6, 2), (6, 3)}
SHADE = '#2a4c58'
LIGHT = '#f8e8a0'
STRAW_OLIVE = ['#3a5434', '#5a7038', '#8a9448', '#b89040', '#d8b860', '#f0dc98']
LEAF_LIP = ['#3a5434', '#5a7038', '#8a9448', '#c4c070', '#d8b860']
TIMBER = ['#3a2a22', '#5a3e2a', '#8a6238', '#b8895a']


# the ramps each kit folds to: its own material and what grows on it, so nothing in it turns to
# another material's colour (the teal shade in an earth bank read as navy blocks, review round 1)
KIT_RAMPS = {
    'kk-road': ['earth', 'laterite', 'straw', 'leaf', 'timber'],
    'kk-moat': ['laterite', 'honey', 'teal', 'leaf'],
    'kk-tier': ['honey', 'leaf', 'straw', 'earth'],
    'kk-top': ['bleached', 'slate', 'straw'],
}


def floored(image, colours):
    # nothing darker than the darkest of the kit's own ramps
    values = np.asarray(image).astype(float)
    floor = colours[np.argmin(colours.sum(axis=1))]
    dark = (values[..., 3] > 0) & (values[..., :3].sum(axis=2) < floor.sum())
    values[dark, :3] = floor

    return Image.fromarray(values.astype(np.uint8), 'RGBA')


def atlas_of(rows, open_cells=frozenset(), kit='kk-road'):
    sheet = Image.new('RGBA', (BLOCK * 8, BLOCK * 8))
    for y, row in enumerate(rows):
        if len(row) != 8:
            raise ValueError(f'atlas row {y} has {len(row)} cells')
        for x, cell in enumerate(row):
            mode = None if (y, x) in OPEN_CELLS | open_cells else CLOSING[y]
            sheet.paste(cells.closed(cell, mode) if mode else cell.convert('RGBA'), (x * BLOCK, y * BLOCK))

    colours = ramp(*KIT_RAMPS[kit])

    return floored(toward_ramps(fold(sheet, COLOURS), 0.3, palette=colours, lift=False), colours)


def edge_lit(cell, side, lit, strength=1.0):
    # the outer four columns of a cap or a face: warmed toward the sun on the lit side, shaded
    # toward the teal on the other; no outline, so the joints carry on to the edge
    values = array(cell)
    columns = [0, 1, 2, 3] if side == 'left' else [15, 14, 13, 12]
    factor, colour = (1.18, np.array(rgb(LIGHT))) if lit else (0.7, np.array(rgb(SHADE)))
    for x, share in zip(columns, (1.0, 0.75, 0.5, 0.25)):
        share *= strength
        column = values[:, x, :3]
        column *= 1 + (factor - 1) * share
        column += (colour - column) * 0.3 * share

    return picture(values)


def bitten(cell, side, rows=2, ragged=None):
    # the outer top corner worn away, and on earth a ragged edge down the side
    values = np.asarray(cell).copy()
    x0 = 0 if side == 'left' else BLOCK - 1
    step = 1 if side == 'left' else -1
    top = int(np.argmax(values[:, x0, 3] > 0)) if (values[:, x0, 3] > 0).any() else 0
    for i in range(rows):
        for j in range(rows - i):
            values[top + i, x0 + step * j] = 0
    if ragged is not None:
        rng = np.random.default_rng(ragged)
        for y in range(top + rows + 1, BLOCK):
            if rng.random() < 0.35:
                values[y, x0] = 0
                if rng.random() < 0.3:
                    values[y, x0 + step] = 0

    return Image.fromarray(values, 'RGBA')


def caps_from(tops, ragged=False):
    left = bitten(edge_lit(tops[0], 'left', True), 'left', ragged=1 if ragged else None)
    right = bitten(edge_lit(tops[1], 'right', False), 'right', ragged=2 if ragged else None)

    return [left, right]


def faces_from(fill, ragged=False):
    lit = [edge_lit(cell, 'left', True) for cell in fill[2:4]]
    shade = [edge_lit(cell, 'right', False) for cell in fill[4:6]]
    if ragged:
        lit = [bitten(cell, 'left', 0, ragged=seed) for seed, cell in enumerate(lit)]
        shade = [bitten(cell, 'right', 0, ragged=seed + 5) for seed, cell in enumerate(shade)]

    return lit + shade


def darker(cells_list, factor, colour=SHADE, share=0.2):
    return cells.shaded(cells_list, factor, colour, share)


def calmer(cells_list, contrast):
    out = []
    for cell in cells_list:
        values = array(cell)
        solid = values[..., 3] > 0
        mean = values[solid][:, :3].mean(axis=0)
        values[..., :3] = mean + (values[..., :3] - mean) * contrast
        out.append(picture(values))

    return out


def recoloured(cells_list, names, strength=0.85):
    return [to_ramp(cell, names, strength) for cell in cells_list]


def lip_folded(cell, colours, rows=6, cool_only=False):
    # the lip's grass in its first rows onto the lip's own colours (straw and olive, or leaf), its
    # light and shade kept; on earth only the cool specks Krea scattered in it
    values = array(cell)
    top = values[:rows]
    red, green, blue = top[..., 0], top[..., 1], top[..., 2]
    pick = (top[..., 3] > 0) & ((blue > red - 10) if cool_only else (green > red - 30))
    if pick.any():
        ramp_rgb = np.array([rgb(colour) for colour in colours], dtype=float)
        light = top[..., :3].mean(axis=2)
        index = np.clip((light / 255 * len(ramp_rgb) * 1.25).astype(int), 0, len(ramp_rgb) - 1)
        top[pick, :3] = ramp_rgb[index[pick]]
    values[:rows] = top

    return picture(values)


def earthed(band, surface):
    # the top strip's courses under its lip were painted slate: the same lumps in the earth ramp
    values = band.copy()
    values.paste(to_ramp(cells.body_of(band, surface + 2), ['earth'], 0.8), (0, surface + 2))

    return values


def road():
    band, surface = cells.top_band('kk-tile-road-top', 84)
    band = earthed(band, surface)
    body = cells.body_of(band, surface)
    tops = [lip_folded(cell, STRAW_OLIVE, cool_only=True) for cell in cells.band_cells(band, surface - 3, 8)]
    lumps = cells.texture_cells('kk-tile-road-fill', 205, body, 16)
    fill = darker(calmer(recoloured(cells.calmest(lumps, 8), ['earth'], 0.5), 0.75), 0.85, share=0)
    deep = darker(calmer(recoloured(lumps[8:], ['earth'], 0.8), 0.75), 0.72, share=0)
    under = cells.under_row('kk-tile-road-under', 160, body)
    hang = [to_colours(cell, TIMBER, 0.5) for cell in cells.hang_below('kk-tile-road-under', 160, body)]
    halves = [cells.tread(top) for top in tops[:4]]
    ledges = [lip_folded(cell, STRAW_OLIVE, cool_only=True) for cell in cells.ledge_row(cells.piece('kk-tile-road-ledges', 1, 205, body), 3)]
    ledges = recoloured(ledges, ['earth'], 0.5)
    back = recoloured(cells.texture_cells('kk-tile-tunnel-back', 200, body, 8), ['earth'])

    return atlas_of([
        tops, fill, deep, [*caps_from(tops, True), *faces_from(fill, True), *cells.inner(tops[0])],
        under, hang, halves + ledges, back,
    ], kit='kk-road')


def desaturated(cell, share):
    values = array(cell)
    grey = values[..., :3].mean(axis=2, keepdims=True)
    values[..., :3] -= (values[..., :3] - grey) * share

    return picture(values)


def mossy(cell, seed=4):
    # a patch of moss over about a third of the cell, in the leaf ramp's darks
    rng = np.random.default_rng(seed)
    values = array(cell)
    leaf = np.array([rgb(colour) for colour in ['#24382c', '#3a5434', '#5a7038']], dtype=float)
    yy, xx = np.mgrid[0:BLOCK, 0:BLOCK]
    patch = ((xx - 4) ** 2 / 40 + (yy - 11) ** 2 / 22 < 1) & (rng.random((BLOCK, BLOCK)) < 0.85)
    values[patch, :3] = leaf[rng.integers(0, 3, patch.sum())]

    return picture(values)


def missing_brick(cell):
    # a brick gone from the face: a dark hole with its lower edge lit
    values = array(cell)
    values[5:10, 4:11, :3] = rgb('#4a1e1a')
    values[10, 4:11, :3] = rgb('#cf6a38')

    return picture(values)


def pitted(cell, seed=7):
    rng = np.random.default_rng(seed)
    values = array(cell)
    for _ in range(9):
        x, y = rng.integers(1, BLOCK - 1, 2)
        values[y, x, :3] = rgb('#4a1e1a')
        values[y + 1, x, :3] = rgb('#e89a54')

    return picture(values)


def moat():
    band, surface = cells.top_band('kk-tile-moat-top', 131)
    body = cells.body_of(band, surface)
    tops = cells.band_cells(band, surface - 2, 8)
    # the band's two pitted laterite courses under its kerb, a little less saturated, three of them
    # broken up (moss, a missing brick, pits) so the face stops repeating; the deep the same darker
    fill = [desaturated(cell, 0.15) for cell in cells.band_cells(band, band.height - BLOCK, 8)]
    fill[5], fill[6], fill[7] = mossy(fill[5]), missing_brick(fill[6]), pitted(fill[7])
    deep = darker(fill[3:] + fill[:3], 0.8, share=0)
    under = cells.under_row('kk-tile-moat-under', 157, body)
    hang = cells.hang_below('kk-tile-moat-under', 157, body)
    halves = [cells.tread(top) for top in tops[:4]]
    ledges = recoloured(cells.ledge_row(cells.piece('kk-tile-moat-piers', 1, 150, body), 2), ['laterite', 'honey'], 0.7)
    back = darker(deep, 0.65, SHADE, 0.35)

    return atlas_of([
        tops, fill, deep, [*caps_from(tops), *faces_from(fill), *cells.inner(tops[0])],
        under, hang, halves + ledges, back,
    ], kit='kk-moat')


def cornice_honeyed(cell, lip=4):
    # the cornice's shadow under the grass lip in the honey ramp's own shade, not navy
    under = to_colours(cell.crop((0, lip, BLOCK, BLOCK)), HONEY, 0.85)
    out = cell.copy()
    out.paste(under, (0, lip))

    return out


def honeyed(cells_list):
    # the lichen painted near-black teal is the honey ramp's brown shade, the faces honey-buff
    return [to_colours(cell, HONEY, 0.85) for cell in cells_list]


def tier():
    band, surface = cells.top_band('kk-tile-tier-top', 121)
    other, other_surface = cells.top_band('kk-tile-tier-top-b', 112)
    other = matched(other, band, 0.7)
    body = cells.body_of(band, surface)
    tops = cells.band_cells(band, surface - 3, 4) + cells.band_cells(other, other_surface - 3, 4)
    tops = [cornice_honeyed(lip_folded(top, LEAF_LIP)) for top in tops]
    # the body calm and a step darker than the lit lip, so the terrace reads in front of the wall
    blocks = cells.texture_cells('kk-tile-tier-fill', 176, body, 16, 0.3)
    fill = calmer([to_colours(seamless(cell), TIER_FILL, 0.85) for cell in blocks[:8]], 0.7)
    deep = calmer([to_colours(seamless(cell), TIER_DEEP, 0.85) for cell in blocks[8:]], 0.7)
    under = cells.under_row('kk-tile-tier-under', 196, body)
    hang = cells.hang_below('kk-tile-tier-under', 196, body)
    halves = [cells.tread(top) for top in tops[:4]]
    ledges = [cornice_honeyed(lip_folded(cell, LEAF_LIP)) for cell in cells.ledge_row(cells.piece('kk-tile-tier-ledges', 1, 200, body), 3)]
    back = darker(cells.texture_cells('kk-tile-tier-backwall', 170, None, 8), 0.92, share=0)

    return atlas_of([
        tops, fill, deep, [*caps_from(tops), *faces_from(fill), *cells.inner(tops[0])],
        under, hang, halves + ledges, back,
    ], kit='kk-tier')


def seamless(cell):
    # a joint painted down both of a cell's sides draws a double line where two cells meet: the
    # right one goes, taking the column beside it
    values = np.asarray(cell).copy()
    light = values[..., :3].astype(float).mean(axis=2)
    if light[:, 15].mean() < light[:, 8].mean() * 0.8:
        values[:, 15] = values[:, 14]

    return Image.fromarray(values, 'RGBA')


# the bare stone falls from light to dark going down: a pale cornice, a grey fill, a slate deep
TOP_LIT = ['#8a9088', '#dcd8c0', '#dcd8c0', '#f4f0dc']
TOP_FILL = ['#5c7890', '#8a9088', '#b8b8a4', '#b8b8a4']
TOP_FILL2 = ['#3d5068', '#5c7890', '#8a9088', '#8a9088']
TOP_DEEP = ['#2c4a5c', '#3d5068', '#5c7890', '#5c7890']
HONEY = ['#5a4634', '#8c6c46', '#b88e56', '#dcb878', '#f2deaa']
TIER_FILL = ['#8c6c46', '#b88e56', '#b88e56', '#dcb878']
TIER_DEEP = ['#5a4634', '#8c6c46', '#8c6c46', '#b88e56']


def gold_edge(cell):
    # a pale gold top edge, one pixel, where the storm sun catches the cornice
    values = np.asarray(cell).copy()
    for x in range(BLOCK):
        solid = np.nonzero(values[:, x, 3] > 0)[0]
        if len(solid) and solid[0] < 6:
            values[solid[0], x, :3] = rgb(LIGHT)

    return Image.fromarray(values, 'RGBA')


def leaning_left(cell):
    # the dry tufts on the lip lean away from the storm, to the left
    return cell.transpose(Image.Transpose.FLIP_LEFT_RIGHT)


def top():
    band, surface = cells.top_band('kk-tile-top-top', 137)
    body = to_ramp(cells.body_of(band, surface), ['slate', 'bleached'], 0.7)
    tops = [gold_edge(leaning_left(to_colours(cell, TOP_LIT, 0.85))) for cell in cells.band_cells(band, surface - 3, 8)]
    blocks = cells.texture_cells('kk-tile-top-fill', 128, None, 16)
    # the first course pale, the second already slate: a kit laid with `fillCourses`
    fill = [to_colours(cell, TOP_FILL, 0.9) for cell in blocks[:4]] + [to_colours(cell, TOP_FILL2, 0.9) for cell in blocks[4:8]]
    deep = [to_colours(cell, TOP_DEEP, 0.9) for cell in blocks[8:]]
    under = recoloured(cells.under_row('kk-tile-top-under', 138, body), ['slate', 'bleached'], 0.6)
    hang = recoloured(cells.hang_below('kk-tile-top-under', 138, body), ['slate', 'bleached'], 0.6)
    halves = [cells.tread(cell) for cell in tops[:4]]
    ledges = [to_colours(cell, TOP_LIT, 0.7) for cell in cells.ledge_row(cells.piece('kk-tile-top-ledges', 1, 130, body), 3)]
    back = darker(recoloured(cells.texture_cells('kk-tile-tier-backwall', 170, None, 8), ['bleached'], 0.8), 0.85, '#5c7890', 0.15)

    return atlas_of([
        tops, fill, deep, [*caps_from(tops), *faces_from(fill), *cells.inner(tops[0])],
        under, hang, halves + ledges, back,
    ], kit='kk-top')


KITS = {'kk-road': road, 'kk-moat': moat, 'kk-tier': tier, 'kk-top': top}
KIT_OPTIONS = {name: {'depthShade': 0.1, 'depthMax': 0.4} for name in KITS}


def from_sheet_or_strips(name, make):
    # kk_blocks reads this module's ramps, so it is imported here and not at the top
    import kk_blocks

    kit = name.removeprefix('kk-')

    return kk_blocks.block_kit(kit) if kk_blocks.has_sheet(kit) else make()


def kits(names=None):
    return {name: from_sheet_or_strips(name, make) for name, make in KITS.items() if not names or name in names}
