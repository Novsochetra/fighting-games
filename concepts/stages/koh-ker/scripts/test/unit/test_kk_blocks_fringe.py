import sys
import unittest
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kk_blocks_fringe import band_end, from_band_down, hangs, under_band  # noqa: E402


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

    def test_the_band_ends_where_the_fringe_opens_up(self):
        values = np.zeros((40, 40, 4), np.uint8)
        values[0, ::2] = 255
        values[1:10] = 255
        values[10:, ::3] = 255

        self.assertEqual(band_end(Image.fromarray(values, 'RGBA')), 10)

    def test_a_cell_keeps_the_bands_lower_half_under_a_long_fringe(self):
        values = np.zeros((60, 40, 4), np.uint8)
        values[:20] = 255
        values[20:, ::3] = 255

        self.assertEqual(under_band(Image.fromarray(values, 'RGBA')).height, 50)

    def test_a_cell_keeps_half_as_much_band_as_fringe_under_a_thick_band(self):
        values = np.zeros((60, 40, 4), np.uint8)
        values[:40] = 255
        values[40:, ::3] = 255

        self.assertEqual(under_band(Image.fromarray(values, 'RGBA')).height, 30)


if __name__ == '__main__':
    unittest.main()
