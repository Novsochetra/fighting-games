import sys
import unittest
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from sp_layers_west_kit import alone, broken, dusted, lead, quilted, seam_between, strip  # noqa: E402

RED, BLUE = (200, 40, 40, 255), (40, 40, 200, 255)


def block(width, height, colour=RED):
    return Image.new('RGBA', (width, height), colour)


def alpha(picture):
    return np.asarray(picture)[..., 3]


class SeamTest(unittest.TestCase):
    def test_a_seam_runs_where_two_pictures_agree(self):
        left, right = np.zeros((6, 8, 4)), np.full((6, 8, 4), 90.0)
        right[:, 5] = 0

        self.assertEqual(seam_between(left, right).tolist(), [5] * 6)

    def test_parts_laid_end_to_end_reach_the_width_with_no_gap(self):
        row = quilted([block(30, 10), block(24, 10, BLUE), block(40, 10)], 200, overlap=6)

        self.assertEqual(row.size, (200, 10))
        self.assertTrue((alpha(row) == 255).all())


class StripTest(unittest.TestCase):
    def test_a_piece_stands_on_its_foot_row_past_the_lead(self):
        laid = strip(50, [(block(4, 6), 10, 19)], height=30, start=20)

        self.assertEqual(laid.size, (70, 30))
        self.assertEqual(laid.getchannel('A').getbbox(), (30, 14, 34, 20))

    def test_a_piece_may_run_off_either_side(self):
        laid = strip(10, [(block(8, 4), -5, 9), (block(8, 4), 7, 9)], height=10)

        self.assertEqual(laid.getchannel('A').getbbox(), (0, 6, 10, 10))

    def test_the_lead_grows_with_the_layers_pace(self):
        self.assertEqual([lead(pace) for pace in (0.12, 0.25, 0.45, 0.6)], [64, 134, 240, 320])


class PieceTest(unittest.TestCase):
    def test_what_reaches_in_from_a_neighbour_is_left_out(self):
        sheet = Image.new('RGBA', (40, 20))
        sheet.paste(block(20, 16), (4, 4))
        sheet.paste(block(6, 6, BLUE), (34, 2))

        self.assertEqual(alone(sheet).getchannel('A').getbbox(), (4, 4, 24, 20))

    def test_a_broken_end_stands_further_back_at_the_top(self):
        gone = (alpha(broken(block(80, 60), 'left', 30)) == 0).sum(axis=1)

        self.assertGreater(gone[:5].mean(), gone[-5:].mean() + 10)

    def test_dust_lies_low_and_leaves_clear_pixels_clear(self):
        wall = Image.new('RGBA', (4, 20))
        wall.paste(block(2, 20), (0, 0))
        values = np.asarray(dusted(wall, (255, 255, 255), 0.5, (5, 15)))

        self.assertEqual(values[2, 0].tolist(), list(RED))
        self.assertGreater(values[19, 0, 1], RED[1] + 80)
        self.assertEqual(values[:, 3].sum(), 0)


if __name__ == '__main__':
    unittest.main()
