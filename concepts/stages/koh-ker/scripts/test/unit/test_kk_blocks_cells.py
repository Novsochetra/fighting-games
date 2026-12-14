import sys
import unittest
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from kk_blocks_cells import half_cell, lip_over, tiling_window, tucked, variants  # noqa: E402


def stripes(width, period):
    values = np.zeros((16, width, 4), np.uint8)
    values[..., 3] = 255
    values[..., 0] = (np.arange(width) % period * 40)[None, :]

    return Image.fromarray(values, 'RGBA')


def one_repeating_window(width, start):
    values = np.random.default_rng(1).integers(0, 255, (16, width, 4)).astype(np.uint8)
    values[..., 3] = 255
    values[:, start + 15] = values[:, start]

    return Image.fromarray(values, 'RGBA')


class CellsTest(unittest.TestCase):
    def test_the_window_that_repeats_sideways_is_chosen(self):
        image = one_repeating_window(32, 5)
        cell = tiling_window(image, (0, 0, 32, 16), (1,))

        self.assertTrue(np.array_equal(np.asarray(cell), np.asarray(image)[:, 5:21]))

    def test_variants_fill_the_count_with_shifted_copies(self):
        cells = variants([stripes(16, 16)], 4)

        self.assertEqual(len(cells), 4)
        self.assertFalse(np.array_equal(np.asarray(cells[0]), np.asarray(cells[1])))

    def test_a_lip_covers_only_the_top_rows(self):
        cell = Image.new('RGBA', (16, 16), (90, 60, 48, 255))
        lip = Image.new('RGBA', (16, 16), (100, 130, 55, 255))
        values = np.asarray(lip_over(cell, lip))

        self.assertEqual(tuple(values[0, 0]), (100, 130, 55, 255))
        self.assertEqual(tuple(values[15, 0]), (90, 60, 48, 255))

    def test_a_tread_lies_in_the_top_half(self):
        values = np.asarray(half_cell(Image.new('RGBA', (16, 16), (90, 60, 48, 255))))

        self.assertTrue((values[:8, :, 3] == 255).all())
        self.assertTrue((values[8:, :, 3] == 0).all())

    def test_an_inside_corner_is_shaded_on_its_walls_side_only(self):
        cell = Image.new('RGBA', (16, 16), (200, 150, 100, 255))
        left, right = np.asarray(tucked(cell, 'left')), np.asarray(tucked(cell, 'right'))

        self.assertLess(left[8, 0, 0], left[8, 2, 0])
        self.assertLess(left[8, 2, 0], left[8, 15, 0])
        self.assertEqual(left[8, 15, 0], 200)
        self.assertTrue(np.array_equal(right, left[:, ::-1]))


if __name__ == '__main__':
    unittest.main()
