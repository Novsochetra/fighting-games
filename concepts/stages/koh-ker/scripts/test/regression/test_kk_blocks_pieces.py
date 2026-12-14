import sys
import unittest
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kk_blocks_pieces import strip_cells  # noqa: E402


class StripBugsTest(unittest.TestCase):
    # the lip's last cell is the right cap's: scaled to a width between whole cells it was a sliver,
    # and the moat's and the tier's right caps came out with no lip
    def test_a_strips_last_cell_is_a_whole_cell(self):
        for width in (100, 112, 130):
            cells = strip_cells(Image.new('RGBA', (width, 30), (200, 140, 80, 255)))
            last = np.asarray(cells[-1])[..., 3]

            self.assertTrue((last > 0).all(), f'a strip {width} wide ends in a sliver')


if __name__ == '__main__':
    unittest.main()
