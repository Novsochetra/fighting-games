import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from sheets import LONG_BAR, PEBBLE, block_sheet, saved  # noqa: E402

from kk_blocks_pieces import has_hole, parts_of, sorted_pieces  # noqa: E402
from kk_cut import unmixed  # noqa: E402


class PiecesTest(unittest.TestCase):
    def test_tells_the_six_pieces_apart(self):
        found = sorted_pieces(unmixed(block_sheet()))

        self.assertTrue(has_hole(found['frame']))
        self.assertFalse(has_hole(found['block']))
        self.assertAlmostEqual(found['bar'].width / found['bar'].height, 3, delta=0.2)
        self.assertLess(found['single'].width, found['block'].width / 2)
        self.assertGreater(np.asarray(found['lip'])[..., 1].mean(), np.asarray(found['fringe'])[..., 1].mean())

    def test_a_sheet_without_a_bar_says_what_is_missing(self):
        with self.assertRaisesRegex(ValueError, '0 bars'):
            sorted_pieces(unmixed(block_sheet(bar=None)))

    def test_a_bar_painted_long_is_still_the_bar(self):
        found = sorted_pieces(unmixed(block_sheet(bar=LONG_BAR)))

        self.assertAlmostEqual(found['bar'].width / found['bar'].height, 15, delta=0.5)
        self.assertGreater(found['fringe'].width, found['bar'].width)

    def test_pieces_painted_close_are_not_welded(self):
        found = sorted_pieces(unmixed(block_sheet(frame_left=532)))

        self.assertLess(found['block'].width, 440)
        self.assertTrue(has_hole(found['frame']))

    def test_a_pebble_is_not_taken_for_the_single(self):
        found = sorted_pieces(unmixed(block_sheet(pebble=PEBBLE)))

        self.assertGreater(found['single'].width, 100)

    def test_a_long_bar_keeps_its_rounded_ends(self):
        with tempfile.TemporaryDirectory() as folder:
            bar = parts_of(saved(block_sheet(bar=LONG_BAR), folder))[0]['bar']

        alpha = np.asarray(bar)[..., 3]
        self.assertEqual(bar.size, (48, 16))
        self.assertEqual(alpha[0, 0], 0, 'the left end is rounded')
        self.assertEqual(alpha[0, -1], 0, 'the right end is rounded')
        self.assertTrue((alpha[:, 16:32] == 255).all(), 'the middle block is whole')

    def test_parts_are_cut_to_world_size(self):
        with tempfile.TemporaryDirectory() as folder:
            parts, palette = parts_of(saved(block_sheet(), folder))

        self.assertEqual(len(parts['block']), 3)
        self.assertEqual([cell.size for cell in parts['block'][0]], [(16, 16)] * 3)
        self.assertEqual(parts['bar'].size, (48, 16))
        self.assertNotIn('frame', parts, 'no cell is cut from the frame')
        self.assertLessEqual(len(palette), 24)


if __name__ == '__main__':
    unittest.main()
