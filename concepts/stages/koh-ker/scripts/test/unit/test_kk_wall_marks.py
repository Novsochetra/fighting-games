import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from kk_wall_marks import drain, niche  # noqa: E402

STONE = (123, 45, 67)


class WallMarksTest(unittest.TestCase):
    def test_a_niches_frame_and_sill_are_the_stone_it_is_given(self):
        piece = niche(STONE, 14, 18)

        self.assertEqual(piece.getpixel((13, 17)), (*STONE, 255))
        self.assertEqual(piece.getpixel((0, 0)), (*(int(channel * 0.85) for channel in STONE), 255))

    def test_a_drains_voussoirs_are_the_stone_it_is_given(self):
        piece = drain(STONE)

        self.assertEqual(piece.getpixel((0, 15)), (*STONE, 255))
        self.assertEqual(piece.getpixel((11, 1)), (*STONE, 255))


if __name__ == '__main__':
    unittest.main()
