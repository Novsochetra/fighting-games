"""A Koh Ker tile kit cut from one block sheet (batch 2, `kk-tile-<kit>-blocks`), the way a hand-made
tileset is built: one rounded block cut 3 x 3, a bar for ledges and treads, a lip strip laid over
every top, and a fringe hung under every underside. Every cell but the fringe comes from the one
painting, so the kit has one palette, one light and one stone size; the fringe comes from its own
paintings where one hangs (`kk_blocks_fringe.py`), moved onto that palette. The sheet's frame only
tells the block apart: the dark bevel round its hole would show as notches in tops and faces, so an
inside corner is a top shaded by its wall.

    python3 kk_blocks.py <kit> [sheet.png] [twin.png]   writes ../out/blocks/kit-kk-<kit>.png and a preview

With no sheet given, it reads `kk-tile-<kit>-blocks` and `-b` from the paintings folder, the ones
the cutter can read. The atlas
has the rows of `kk_kits.py` (tile-cells.js in the game), so the game reads it as any other kit.
"""
import sys
from pathlib import Path

from kit_cells import HALF
from kk_blocks_cells import (
    closed_row, grid, half_cell, lip_over, rolled, shade, stitched, tiling_window, tucked, variants,
)
from kk_blocks_fringe import hanging_cells
from kk_blocks_pieces import parts_of
from kk_blocks_tone import matched
from kk_cut import PAINTINGS
from kk_kits import KIT_RAMPS, floored
from ramps import ramp, toward_ramps

OUT = Path(__file__).resolve().parent.parent / 'out/blocks'
# a kit's own depth shade (koh-ker.js): deep courses at one step, the back wall at two
DEPTH = {'road': 0.08, 'moat': 0.08, 'tier': 0.12, 'top': 0.1}
# the block's edges and middle, inside its rounded corners: (x range, y range, axes it repeats on)
WINDOWS = {
    'top': ((12, 36), (0, 16), (1,)), 'bottom': ((12, 36), (32, 48), (1,)),
    'left': ((0, 16), (12, 36), (0,)), 'right': ((32, 48), (12, 36), (0,)), 'centre': ((12, 36), (12, 36), (0, 1)),
}


def tiling(block, part):
    (left, right), (top, bottom), axes = WINDOWS[part]

    return tiling_window(stitched(block), (left, top, right, bottom), axes)


def top_row(blocks, lips):
    plain = [tiling(block, 'top') for block in blocks]

    return [lip_over(cell, lips[i % len(lips)]) for i, cell in enumerate(variants(plain, 8))]


def side_row(blocks, lip, tops):
    caps = [lip_over(blocks[0][0][0], lip[0]), lip_over(blocks[0][0][2], lip[-1])]
    lit = variants([tiling(block, 'left') for block in blocks], 2, 0, HALF)
    shaded = variants([tiling(block, 'right') for block in blocks], 2, 0, HALF)
    inners = [tucked(tops[0], 'left'), tucked(tops[1], 'right')]

    return [*closed_row(caps, 'below'), *closed_row(lit + shaded, 'all'), *closed_row(inners, 'below')]


def under_row(blocks):
    plain = [tiling(block, 'bottom') for block in blocks]
    corners = [blocks[0][2][0], blocks[0][2][2]]

    return [*closed_row(variants(plain, 6), 'above'), *corners]


def ledge_row(bar, lips):
    left, middle, right = grid(bar)[0]

    return [
        lip_over(left, lips[0]), lip_over(middle, lips[2 % len(lips)]),
        lip_over(rolled(middle, HALF, 0), lips[3 % len(lips)]), lip_over(right, lips[-1]),
    ]


def tread_row(first, lips):
    bar_cells = grid(first['bar'])[0]
    treads = bar_cells + [first['single'] or bar_cells[1]]

    return [half_cell(cell) for cell in treads] + ledge_row(first['bar'], lips)


def kit_rows(kit, sheets, hanging=None):
    first = sheets[0]
    blocks = [part['block'] for part in sheets]
    lips = [cell for part in sheets for cell in part['lip'][1:-1]]

    tops = top_row(blocks, lips)
    fill = variants([tiling(block, 'centre') for block in blocks], 8, HALF, HALF)
    hang = variants(hanging or [cell for part in sheets for cell in part['fringe'][1:-1]], 8)

    return [
        closed_row(tops, 'below'), closed_row(fill, 'all'), closed_row(shade(fill, DEPTH[kit]), 'all'),
        side_row(blocks, first['lip'], tops), under_row(blocks), hang, tread_row(first, lips),
        closed_row(shade(fill, DEPTH[kit] * 2), 'all'),
    ]


def painted(name):
    return Path(name).exists() or (PAINTINGS / f'{name}_00001_.png').exists()


# a seed's painting often comes out with a piece missing or welded; the other seed alone still makes a whole kit
def readable_sheets(sources):
    sheets, palette = [], None
    for source in [source for source in sources if painted(source)]:
        try:
            parts, own = parts_of(source)
        except ValueError as problem:
            print(f'{source}: {problem}', file=sys.stderr)
            continue

        sheets.append(parts)
        palette = own if palette is None else palette

    if not sheets:
        raise ValueError(f'no block sheet of {sources} can be cut')

    return sheets, palette


def block_kit(kit, source=None, twin_source=None):
    sources = [source or f'kk-tile-{kit}-blocks', twin_source or f'kk-tile-{kit}-blocks-b']
    sheets, palette = readable_sheets(sources)

    fringes = [f'kk-tile-{kit}-fringe{seed}' for seed in ('', '-b', '-c', '-d', '-e', '-f')]
    fringes = [name for name in fringes if painted(name)]

    atlas = stitched(kit_rows(kit, matched(sheets[:2], palette), hanging_cells(fringes, palette)))
    colours = ramp(*KIT_RAMPS[f'kk-{kit}'])

    return floored(toward_ramps(atlas, 0.3, palette=colours, lift=False), colours)


def has_sheet(kit):
    return painted(f'kk-tile-{kit}-blocks') or painted(f'kk-tile-{kit}-blocks-b')


if __name__ == '__main__':
    from kk_blocks_preview import preview

    name = sys.argv[1]
    atlas = block_kit(name, *sys.argv[2:4])

    OUT.mkdir(parents=True, exist_ok=True)
    atlas.save(OUT / f'kit-kk-{name}.png')
    preview(atlas).save(OUT / f'preview-kk-{name}.png')
    print(OUT / f'kit-kk-{name}.png')
