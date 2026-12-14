"""A Koh Ker kit's underside row from its own fringe paintings (`kk-tile-<kit>-fringe`, `-b` to `-f`).

Asked for among the block sheet's pieces, the fringe comes back as a second strip to walk on; painted
alone it hangs (`concepts/stages/fringe_batch.py`). Its colours are moved onto the block sheet's
palette, so the row still belongs to the kit.
"""
import numpy as np

from kk_blocks_cells import walk_line
from kk_blocks_pieces import SHEET_JOIN, by_shape, shared_palette, sheet, strip_cells
from kk_cut import sheet_pieces

# a strip that hangs is mostly magenta along its bottom; a wall course or a grass strip is solid there
OPEN_BOTTOM = 0.6


# the painter stands some of what the words name (mushrooms, a nest) on top of the band: the row
# hangs from the band, so whatever stands above it goes
def from_band_down(strip):
    return strip.crop((0, walk_line(strip), strip.width, strip.height))


# a seed can come back as a course of blocks or a strip of grass: only one that hangs is kept
def hangs(strip):
    alpha = np.asarray(strip.getchannel('A')) > 0

    return alpha[len(alpha) * 3 // 4:].mean() < OPEN_BOTTOM


def hanging_cells(sources, palette):
    cells = []
    for source in sources:
        image, _ = shared_palette(sheet(source), palette)
        _, _, strips = by_shape([piece for _, piece in sheet_pieces(None, source=image, join=SHEET_JOIN)])

        for strip in [from_band_down(strip) for strip in strips]:
            if hangs(strip):
                cells += strip_cells(strip)[1:-1]

    return cells
