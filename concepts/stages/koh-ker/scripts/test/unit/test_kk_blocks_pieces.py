import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from sheets import block_sheet, saved  # noqa: E402

from kk_blocks_pieces import frame_size, has_hole, parts_of, sorted_pieces, wall_share  # noqa: E402
from kk_cut import unmixed  # noqa: E402


def ring(size, wall):
    image = Image.new('RGBA', (size, size), (90, 60, 48, 255))
    ImageDraw.Draw(image).rectangle((wall, wall, size - wall - 1, size - wall - 1), fill=(0, 0, 0, 0))

    return image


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
            sorted_pieces(unmixed(block_sheet(with_bar=False)))

    def test_a_wall_a_third_thick_makes_a_one_cell_ring(self):
        self.assertAlmostEqual(wall_share(ring(300, 100)), 1 / 3, places=2)
        self.assertEqual(frame_size(ring(300, 100)), (48, 1))

    def test_a_thin_wall_takes_a_bigger_frame(self):
        self.assertEqual(frame_size(ring(400, 100)), (64, 1))

    def test_parts_are_cut_to_world_size(self):
        with tempfile.TemporaryDirectory() as folder:
            parts, palette = parts_of(saved(block_sheet(), folder))

        self.assertEqual(len(parts['block']), 3)
        self.assertEqual([cell.size for cell in parts['block'][0]], [(16, 16)] * 3)
        self.assertEqual(parts['bar'].size, (48, 16))
        self.assertLessEqual(len(palette), 24)


if __name__ == '__main__':
    unittest.main()
