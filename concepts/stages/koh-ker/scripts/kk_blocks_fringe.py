"""A Koh Ker kit's underside row from its own fringe painting (`kk-tile-<kit>-fringe` and `-b`).

Asked for among the block sheet's pieces, the fringe comes back as a second strip to walk on; painted
alone it hangs (`concepts/stages/fringe_batch.py`). Its colours are moved onto the block sheet's
palette, so the row still belongs to the kit.
"""
from kk_blocks_cells import walk_line
from kk_blocks_pieces import SHEET_JOIN, by_shape, shared_palette, sheet, strip_cells
from kk_cut import sheet_pieces


# the painter stands some of what the words name (mushrooms, a nest) on top of the band: the row
# hangs from the band, so whatever stands above it goes
def from_band_down(strip):
    return strip.crop((0, walk_line(strip), strip.width, strip.height))


def hanging_cells(sources, palette):
    cells = []
    for source in sources:
        image, _ = shared_palette(sheet(source), palette)
        _, _, strips = by_shape([piece for _, piece in sheet_pieces(None, source=image, join=SHEET_JOIN)])

        for strip in strips:
            cells += strip_cells(from_band_down(strip))[1:-1]

    return cells
