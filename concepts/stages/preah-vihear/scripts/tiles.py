"""The Preah Vihear tile kits (`pv-foot`, `pv-stairs`, `pv-cause`, `pv-edge`), cut from the batch 2
sheets (`pv-tile-…`) into the tile drawer's atlas: `kit-<kit>.png`, 128 x 128, 16 x 16 cells at
world pixels, a row of cells a part:

    0 top x8 (walk line on row 0; row 2 for a grass lip)   4 under x6, underL, underR
    1 fill x8 (course 1 in cells 0-3, course 2 in 4-7      5 hang x8 (under an under, on clear)
      where the kit says `fillCourses`)                    6 half x4 (8 w treads at the cell's
    2 deep x8 (lower courses, darker)                        foot), ledgeL, ledgeM, ledgeM2, ledgeR
    3 capL, capR, faceL x2, faceR x2, innerL, innerR       7 back x8 (the dark wall of a hollow)

Krea painted one kit's sheets in different hues and stone sizes, so each kit is made one material
here: tops and the courses that show their sheets best are cut from them, and the rest is the
same stones relit or painted plain (`kit_paint.py`). The light is from the right: left faces and
the joints are slate, right faces the same stones in the lit ramp (build spec 0.5 and its changes).
A kit painted as a block sheet since (`pv_blocks.py`) is cut from that one painting instead, into
the same rows; these strips stay for a kit without one.
"""
import numpy as np
from PIL import Image

import kit_cells as cells
import body_variety as variety
import painted_cells
import kit_paint as paint
import stairs_body
from kit_cells import BLOCK
from pv_cut import array, fold, matched, picture
from ramps import toward_ramps

COLOURS = 48
FOOT_STONE = ('#5a2620', '#8a3e2c', '#2a2a38')
LATERITE_EARTH = ['#3a2a22', '#8a3e2c', '#b0553a', '#cf7a4a']
CLOSING = ['below', 'all', 'all', 'all', 'above', None, 'below', 'all']
# the half treads keep the clear air under their 8 rows
OPEN_CELLS = {(6, 0), (6, 1), (6, 2), (6, 3)}
EARTH_SHADE = ['#1c2333', '#2a3550', '#5a2620', '#8a3e2c']
LATERITE_SHADE = ['#2a3550', '#5a2620']
EARTH_LIT = ['#2a3550', '#5a2620', '#8a3e2c', '#b0553a', '#cf7a4a']
ROOTS = ['#8a5634', '#5a3a26', '#3a2a22']
SLATE3 = ['#1c2333', '#2a3550', '#3d4e6e']
SUNSET_LIT = ['#1c2333', '#2a3550', '#3d4e6e', '#b8322a']
ROCK3 = ['#2a3550', '#3d4e6e', '#5c4636']
EDGE_ROCK = ['#141a2a', '#1c2333', '#2a3550', '#3d4e6e', '#5a6c8c']
EDGE_DEEP = ['#141a2a', '#1c2333', '#2a3550', '#3d4e6e']
EDGE_STRATA_PITCH = 150
# the causeway's bedrock under its laterite: the ridge's own strata in a dark, warm slate
CAUSE_DEEP = ['#2a2a38', '#3a3440', '#4a3e3e', '#5c4636']
CORNICE = [
    '#5c4636', '#3d4e6e', '#8a6a4a', '#b58450', '#5c4636', '#2a3550', '#3d4e6e', '#5a6c8c',
    '#5a6c8c', '#3d4e6e', '#3d4e6e', '#2a3550', '#1c2333', '#3d4e6e', '#3d4e6e', '#2a3550',
]


def atlas_of(rows, open_cells=frozenset()):
    sheet = Image.new('RGBA', (BLOCK * 8, BLOCK * 8))
    for y, row in enumerate(rows):
        if len(row) != 8:
            raise ValueError(f'atlas row {y} has {len(row)} cells')
        for x, cell in enumerate(row):
            mode = None if (y, x) in OPEN_CELLS | open_cells else CLOSING[y]
            sheet.paste(cells.closed(cell, mode) if mode else cell.convert('RGBA'), (x * BLOCK, y * BLOCK))

    return toward_ramps(fold(sheet, COLOURS))


def faces(fill, shade, lit, shade_edge, lit_edge):
    left = [paint.faced(cell, 'left', shade, shade_edge) for cell in fill[2:4]]
    right = [paint.faced(cell, 'right', lit, lit_edge) for cell in fill[4:6]]

    return left + right


def foot():
    band, surface = cells.top_band('pv-tile-foot-top', 100)
    worn, worn_surface = cells.top_band('pv-tile-foot-top-b', 100)
    worn = matched(worn, band, 0.8)
    body = cells.body_of(band, surface)
    tops = cells.band_cells(band, surface - 2, 4) + cells.band_cells(worn, worn_surface - 2, 4)
    fill = [paint.slate_darks(cell) for cell in cells.shaded(cells.band_cells(band, surface + 14, 8, wrap=True), 0.85)]
    boulders = cells.calmest(cells.texture_cells('pv-tile-foot-fill', 240, body, 16), 8)
    deep = [paint.slate_darks(cell, 0.25) for cell in cells.deeper(boulders, 0.64)]
    cap_left, cap_right = cells.caps('pv-tile-foot-caps', 150, body, lip_rows=2)
    # the shelves' undersides in the same warm earth as the ground under them, not slate
    under = [paint.scalloped(quieter(variety.joints_to(cell), 0.0), seed) for seed, cell in enumerate(fill[:6])]
    hang = [paint.roots_cell(seed, ROOTS, tuft=seed == 7) for seed in range(8)]
    halves = [cells.tread(top) for top in tops[:4]]
    ledges = [cells.built_ledge(top, low) for top, low in zip((tops[0], tops[1], tops[5], tops[2]), under)]
    back = cells.shaded(deep, 0.55, '#2a3550')

    # the first course with warm joints, the second broken by packed earth, a root and a stratum,
    # the deep in big dark stones, strata, a root and earth (review F3)
    first = [variety.joints_to(cell) for cell in fill[:4]]
    second = [quieter(variety.joints_to(cell), 0.0) for cell in fill[4:]]
    second[2] = variety.root_strand(second[2], 4)
    # the deep: the painting's boulders in earth, lower in contrast than the courses above, one
    # with a root through it (review F3)
    low = [quieter(cell, 0.0) for cell in deep]
    low[5] = variety.root_strand(low[5], 9)

    return atlas_of([
        tops, first + second, low, [cap_left, cap_right, *faces(fill, EARTH_SHADE, EARTH_LIT, '#1c2333', '#f4b860'), *cells.inner(tops[0])],
        under + [cells.rounded(under[0], 'left'), cells.rounded(under[1], 'right')], hang, halves + ledges, back,
    ])


# the Cliff Foot's courses quieten below the first: the second course and the deep rows keep two
# thirds of their contrast (the drawer's depth shade darkens them), so the lip and first course
# carry the detail
def quieter(cell, lean, contrast=2 / 3, slate=(28, 35, 51)):
    values = array(cell.convert('RGBA'))
    opaque = values[..., 3] > 0
    mean = values[opaque, :3].mean(axis=0)
    values[..., :3] = mean + (values[..., :3] - mean) * contrast
    values[..., :3] += (np.array(slate) - values[..., :3]) * lean

    return picture(values)


def warmth(cell):
    values = array(cell)

    return values[..., 0].mean() - values[..., 2].mean()


def notch(cell):
    # how many dark pixels sit in the lip's first rows: a hole there reads as a vent in the floor
    values = array(cell)[:6]

    return int(((values[..., :3].mean(axis=2) < 60) & (values[..., 3] > 0)).sum())


def warm_tops(stack, count=8):
    # the warm rounded top course of a stair stack, warmest first, mirrored for more when short
    tops, _, _ = cells.stepped(stack)
    whole = [cell for cell in tops if notch(cell) <= 4]
    picked = sorted(whole, key=warmth, reverse=True)[:count]
    mirrored = [cell.transpose(Image.Transpose.FLIP_LEFT_RIGHT) for cell in picked]

    return cells.repeat_to(picked + mirrored, count)


def stairs():
    stack = cells.piece('pv-tile-stairs-up', 1, 120, None)
    tops = warm_tops(stack)
    cornice = [paint.band_cell(CORNICE, seed) for seed in range(4)]
    # course two from the painted slate wall's blocks, the deep from the painted pale blocks graded
    # into slate, so the courses alternate families
    blocks, deep = painted_cells.stairs_body()
    face_left = [paint.side_lit(cell, 'left', '#141a2a') for cell in blocks[:2]]
    face_right = [paint.side_lit(cell, 'right', '#141a2a') for cell in blocks[2:4]]
    under = cells.under_row('pv-tile-stairs-under-fix-b', 86, blocks[0])
    hang = cells.hang_below('pv-tile-stairs-under-fix-b', 86, blocks[0])
    halves = [cells.tread(top) for top in tops[:4]]
    ledges = [cells.built_ledge(top, low) for top, low in zip(tops[:4], under)]
    back = [paint.block_cell('#1c2333', '#2a3550', '#141a2a', seed + 60) for seed in range(8)]
    caps = [paint.side_lit(tops[0], 'left', '#141a2a'), paint.side_lit(tops[1], 'right', '#141a2a')]

    return atlas_of([
        tops, cornice + blocks, deep, [*caps, *face_left, *face_right, *cells.inner(tops[0])],
        under, hang, halves + ledges, back,
    ])


def cause():
    worn, worn_surface = cells.top_band('pv-tile-cause-top-worn', 98)
    clean, clean_surface = cells.top_band('pv-tile-cause-top', 98)
    clean = matched(clean, worn, 0.6)
    body = cells.body_of(worn, worn_surface)
    tops = cells.band_cells(worn, worn_surface, 5) + cells.band_cells(clean, clean_surface, 3)
    ledge = cells.piece('pv-tile-cause-ledges', 2, 107, None)
    ledge_top = cells.surface_of(ledge, 0.6)
    fill = [paint.toward(cell, '#2a3550', 0.1) for cell in cells.band_cells(ledge, ledge_top + BLOCK, 8, wrap=True)]
    # laterite in more than one make, and the bedrock broken by ledges with straw on them (C2)
    # eight different painted laterite blocks a course, eight others graded darker for the deep
    fill, deep = painted_cells.cause_body()
    caps = [paint.side_lit(tops[0], 'left', '#1c2333'), paint.side_lit(tops[1], 'right', '#1c2333')]
    under = cells.under_row('pv-tile-cause-under-fix', 79, body)
    hang = cells.hang_below('pv-tile-cause-under-fix', 79, body)
    halves = cells.treads(cells.piece('pv-tile-cause-steps', 0, 79, body), 4, tops[:4])
    ledges = cells.ledge_row(ledge)
    back = cells.shaded(cells.texture_cells('pv-tile-backwall', 104, body, 8), 0.75, '#5a3a26')

    return atlas_of([
        tops, fill, deep, [*caps, *lit_faces(fill, '#1c2333'), *cells.inner(tops[0])],
        under, hang, halves + ledges, back,
    ])


def lit_faces(fill, ink):
    return [paint.side_lit(cell, 'left', ink) for cell in fill[2:4]] + [paint.side_lit(cell, 'right', ink) for cell in fill[4:6]]


def edge():
    band, surface = cells.top_band('pv-tile-edge-top', 95)
    body = cells.body_of(band, surface)
    tops = cells.band_cells(band, surface - 2, 8)
    strata, strata_surface = cells.top_band('pv-tile-edge-top', EDGE_STRATA_PITCH)
    fill = [paint.nearest_fold(cell, EDGE_ROCK) for cell in cells.run_cells(strata, strata_surface + 4, 8)]
    # the deep: the same painted strata, taken in another order and graded darker toward the slate
    deep = painted_cells.edge_deep(fill)
    caps = [paint.side_lit(tops[0], 'left', '#141a2a'), paint.side_lit(tops[1], 'right', '#141a2a', warm='#f2843c')]
    edge_faces = [paint.side_lit(cell, 'left', '#141a2a') for cell in fill[2:4]]
    edge_faces += [variety.torn_right(paint.side_lit(cell, 'right', '#141a2a', warm='#f2843c'), seed) for seed, cell in enumerate(fill[4:6])]
    under = [paint.posterized(cell, SLATE3) for cell in cells.under_row('pv-tile-edge-under-fix', 115, body)]
    under[7] = paint.posterized(cells.under_row('pv-tile-edge-under', 115, body)[3], SLATE3)
    hang = [paint.posterized(cell, SLATE3) for cell in cells.hang_below('pv-tile-edge-under', 115, body)]
    halves = [cells.tread(top) for top in tops[:4]]
    ledges = [cells.built_ledge(top, low) for top, low in zip(tops[:4], under)]
    back = cells.shaded(deep, 0.7, '#1c2333')

    return atlas_of([
        tops, fill, deep, [*caps, *edge_faces, *cells.inner(tops[0])], under, hang, halves + ledges, back,
    ], open_cells={(3, 4), (3, 5)})


KITS = {'pv-foot': foot, 'pv-stairs': stairs, 'pv-cause': cause, 'pv-edge': edge}
# drawer options per kit (the backdrop data's `tileKits`): the depth shade from the third course
# down, and the stairs' fill rows split between its first and second course
KIT_OPTIONS = {
    'pv-foot': {'depthShade': 0.1, 'depthMax': 0.4, 'fillCourses': True},
    'pv-stairs': {'depthShade': 0.1, 'depthMax': 0.4, 'fillCourses': True},
    'pv-cause': {'depthShade': 0.1, 'depthMax': 0.4},
    'pv-edge': {'depthShade': 0.1, 'depthMax': 0.4},
}


def kits():
    # pv_blocks reads this module's kit options, so it is imported here and not at the top
    import pv_blocks

    return {name: pv_blocks.from_sheet_or_strips(name, make) for name, make in KITS.items()}
