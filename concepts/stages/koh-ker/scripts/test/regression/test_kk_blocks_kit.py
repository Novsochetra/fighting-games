import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from sheets import THIN_WALL, block_sheet, darker, saved  # noqa: E402

import kk_blocks  # noqa: E402


class BlockKitBugsTest(unittest.TestCase):
    def test_a_darker_twin_does_not_checker_the_fill(self):
        with tempfile.TemporaryDirectory() as folder:
            twin = Path(folder) / 'twin.png'
            darker(block_sheet()).save(twin)
            fill = np.asarray(kk_blocks.block_kit('tier', saved(block_sheet(), folder), twin))[16:32, :, :3]

        means = [fill[:, x:x + 16].mean() for x in range(0, 128, 16)]
        self.assertLess(max(means) - min(means), 4)

    def test_the_frames_bevel_shows_in_no_top_face_or_underside(self):
        with tempfile.TemporaryDirectory() as folder:
            sheets, _ = kk_blocks.readable_sheets([saved(block_sheet(wall=THIN_WALL), folder)])
            atlas = np.asarray(kk_blocks.stitched(kk_blocks.kit_rows(kk_blocks.DEPTH['tier'], sheets))).astype(int)

        # scaled, the bevel blends into colours of its own, but only it is bluer than red
        rows = np.concatenate([atlas[0:16], atlas[48:80]])
        bluish = (rows[..., 2] > rows[..., 0] + 10) & (rows[..., 3] == 255)
        self.assertFalse(bluish.any(), 'the frame\'s bevel shows')


if __name__ == '__main__':
    unittest.main()
