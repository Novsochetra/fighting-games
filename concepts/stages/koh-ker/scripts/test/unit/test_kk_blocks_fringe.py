import sys
import unittest
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kk_blocks_fringe import from_band_down, hangs  # noqa: E402


class FringeTest(unittest.TestCase):
    def test_what_stands_on_the_band_is_cut_away(self):
        values = np.zeros((30, 40, 4), np.uint8)
        values[0:10, 18:22] = 255
        values[10:14] = 255
        values[14:30:2] = 255

        strip = from_band_down(Image.fromarray(values, 'RGBA'))

        self.assertEqual(strip.size, (40, 20))
        self.assertTrue((np.asarray(strip)[0, :, 3] == 255).all(), 'the strip starts with the band')

    def test_teeth_with_gaps_hang_and_a_solid_course_does_not(self):
        values = np.zeros((40, 40, 4), np.uint8)
        values[:10] = 255
        values[10:, ::3] = 255
        self.assertTrue(hangs(Image.fromarray(values, 'RGBA')))

        values[:] = 255
        self.assertFalse(hangs(Image.fromarray(values, 'RGBA')))


if __name__ == '__main__':
    unittest.main()
