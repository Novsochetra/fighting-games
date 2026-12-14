import sys
import unittest
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from kk_blocks_tone import each_cell, matched, mean_colour, toned  # noqa: E402


def plain(colour, size=16):
    return Image.new('RGBA', (size, size), (*colour, 255))


def sheet_of(colour):
    return {'block': [[plain(colour)] * 3] * 3, 'lip': [plain(colour)], 'single': None}


class ToneTest(unittest.TestCase):
    def test_the_mean_leaves_clear_pixels_out(self):
        cell = plain((100, 50, 20))
        cell.paste((0, 0, 0, 0), (0, 0, 8, 16))

        self.assertTrue(np.allclose(mean_colour(cell), (100, 50, 20)))

    def test_a_change_reaches_every_cell_and_keeps_the_rest(self):
        parts = each_cell(sheet_of((100, 50, 20)), lambda cell: toned(cell, np.array([1.5, 1.5, 1.5])))

        self.assertEqual(parts['block'][2][0].getpixel((0, 0)), (150, 75, 30, 255))
        self.assertEqual(parts['lip'][0].getpixel((0, 0)), (150, 75, 30, 255))
        self.assertIsNone(parts['single'])

    def test_a_darker_twin_lands_on_the_first_sheets_colours(self):
        first = sheet_of((120, 80, 60))
        palette = np.array([[120.0, 80, 60], [40, 30, 35]])

        kept, twin = matched([first, sheet_of((84, 56, 42))], palette)

        self.assertIs(kept, first)
        self.assertEqual(twin['block'][1][1].getpixel((0, 0)), (120, 80, 60, 255))

    def test_a_twin_in_another_light_altogether_is_only_toned_so_far(self):
        palette = np.array([[200.0, 200, 200], [80, 80, 80], [50, 50, 50]])

        _, twin = matched([sheet_of((200, 200, 200)), sheet_of((50, 50, 50))], palette)

        self.assertEqual(twin['block'][1][1].getpixel((0, 0)), (80, 80, 80, 255))


if __name__ == '__main__':
    unittest.main()
