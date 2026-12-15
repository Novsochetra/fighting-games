import sys
import unittest
from pathlib import Path
from unittest import mock

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import kk_blocks_fringe  # noqa: E402

LIT = (250, 230, 160)
BAND = (90, 60, 48)
TEETH = (60, 40, 30)


# a fringe as the painter lays it: a lit top over the band, and teeth hanging under it
def strip(band=60, teeth=100, colour=TEETH):
    values = np.zeros((band + teeth, 640, 4), np.uint8)
    values[:band] = (*BAND, 255)
    values[:band // 4] = (*LIT, 255)
    values[band:, ::3] = (*colour, 255)

    return Image.fromarray(values, 'RGBA')


# each painting read is one of the strips, cut from it as the cutter cuts a sheet
def cells_of(*strips):
    module = kk_blocks_fringe
    with mock.patch.object(module, 'sheet'), mock.patch.object(module, 'shared_palette', return_value=(None, None)), \
            mock.patch.object(module, 'sheet_pieces', return_value=[]), \
            mock.patch.object(module, 'by_shape', side_effect=[([], [], [piece]) for piece in strips]):
        return module.hanging_cells([str(i) for i in range(len(strips))], None)


class FringeBugsTest(unittest.TestCase):
    def test_no_hanging_cell_starts_with_the_bands_lit_top(self):
        for cell in cells_of(strip(), strip(band=40, teeth=120)):
            top = np.asarray(cell)[0, :, :3].astype(int)
            self.assertLess(top.sum(axis=1).max(), sum(LIT) - 60, 'the band\'s lit top hangs under the underside')

    def test_the_strip_that_hangs_furthest_fills_the_row_first(self):
        course = strip(band=120, teeth=40, colour=(40, 90, 40))
        cells = cells_of(course, strip())

        bottom = np.asarray(cells[0])[-1].astype(int)
        green = bottom[bottom[:, 3] > 0, 1].mean()
        self.assertLess(abs(green - TEETH[1]), 5, 'a ragged course hangs before a fringe')


if __name__ == '__main__':
    unittest.main()
