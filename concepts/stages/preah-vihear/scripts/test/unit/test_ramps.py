import sys
import unittest
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from ramps import PALETTE, RAMPS, ramp, toward_ramps  # noqa: E402


class RampsTest(unittest.TestCase):
    def test_a_ramp_is_its_materials_colours_in_order(self):
        colours = ramp('laterite', 'slate')

        self.assertEqual(colours.shape, (len(RAMPS['laterite']) + len(RAMPS['slate']), 3))
        self.assertEqual(tuple(colours[0]), (0x5a, 0x26, 0x20))
        self.assertEqual(len(PALETTE), sum(len(colours) for colours in RAMPS.values()))

    def test_a_picture_leans_toward_the_palette_it_is_given(self):
        image = Image.new('RGBA', (2, 2), (100, 100, 100, 255))
        target = np.array([[200.0, 100.0, 0.0]])

        moved = np.asarray(toward_ramps(image, 0.5, target))

        self.assertEqual(tuple(moved[0, 0]), (150, 100, 50, 255))


if __name__ == '__main__':
    unittest.main()
