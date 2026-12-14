"""A Koh Ker kit's underside row from its own fringe paintings (`kk-tile-<kit>-fringe`, `-b` to `-f`).

Asked for among the block sheet's pieces, the fringe comes back as a second strip to walk on; painted
alone it hangs (`concepts/stages/fringe_batch.py`). Its colours are moved onto the block sheet's
palette, so the row still belongs to the kit. A cell hangs from the band's body, its lit top cut off,
as the game draws it right under a block's underside.
"""
import numpy as np

from kk_blocks_cells import walk_line
from kk_blocks_pieces import SHEET_JOIN, by_shape, shared_palette, sheet, strip_cells
from kk_cut import sheet_pieces

# a strip that hangs is mostly magenta along its bottom; a wall course or a grass strip is solid there
OPEN_BOTTOM = 0.6
# a row this solid is still the band the fringe hangs from
SOLID = 0.97
# a cell keeps no more of the band than its lower half, nor more than half as much as it has
# fringe: the band's lit top would draw a bright line under every underside, a second ledge's edge
BAND_KEPT = 0.5


# the painter stands some of what the words name (mushrooms, a nest) on top of the band: the row
# hangs from the band, so whatever stands above it goes
def from_band_down(strip):
    return strip.crop((0, walk_line(strip), strip.width, strip.height))


# a seed can come back as a course of blocks or a strip of grass: only one that hangs is kept
def hangs(strip):
    alpha = np.asarray(strip.getchannel('A')) > 0

    return alpha[len(alpha) * 3 // 4:].mean() < OPEN_BOTTOM


def band_end(strip):
    solid = (np.asarray(strip.getchannel('A')) > 0).mean(axis=1)
    top = next((y for y, share in enumerate(solid) if share >= SOLID), 0)

    return next((y for y in range(top, len(solid)) if solid[y] < SOLID), len(solid))


def under_band(strip):
    end = band_end(strip)
    top = round(max(end * BAND_KEPT, end - (strip.height - end) * BAND_KEPT))

    return strip.crop((0, top, strip.width, strip.height))


def hanging_strips(source, palette):
    image, _ = shared_palette(sheet(source), palette)
    _, _, strips = by_shape([piece for _, piece in sheet_pieces(None, source=image, join=SHEET_JOIN)])

    return [strip for strip in map(from_band_down, strips) if hangs(strip)]


# only the first eight cells are kept, so the strips that hang furthest come first: a course of
# stones with a ragged foot also passes as hanging, and it hung under the top kit's ledges as a
# second course
def hanging_cells(sources, palette):
    strips = [strip for source in sources for strip in hanging_strips(source, palette)]
    strips.sort(key=lambda strip: band_end(strip) / strip.height)

    return [cell for strip in strips for cell in strip_cells(under_band(strip))[1:-1]]
