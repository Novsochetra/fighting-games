import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import pv_blocks  # noqa: E402
import tiles  # noqa: E402
from koh_ker_cutter import KOH_KER, imported  # noqa: E402

(sheets,) = imported(['sheets'], KOH_KER / 'test')
kk_blocks = pv_blocks.kk_blocks


# the two bugs Koh Ker's kits had (kk_blocks_tone.py, kk_blocks_pieces.py) stay fixed in these kits
class BlockKitBugsTest(unittest.TestCase):
    def test_a_darker_twin_does_not_checker_the_fill(self):
        with tempfile.TemporaryDirectory() as folder:
            first, twin = Path(folder) / 'first.png', Path(folder) / 'twin.png'
            sheets.block_sheet().save(first)
            sheets.darker(sheets.block_sheet()).save(twin)
            fill = np.asarray(pv_blocks.block_kit('pv-stairs', [first, twin], fringes=[]))[16:32, :, :3]

        means = [fill[:, x:x + 16].mean() for x in range(0, 128, 16)]
        self.assertLess(max(means) - min(means), 4)

    def test_the_frames_bevel_shows_in_no_top_face_or_underside(self):
        with tempfile.TemporaryDirectory() as folder:
            sheet = sheets.saved(sheets.block_sheet(wall=sheets.THIN_WALL), folder)
            found, _ = kk_blocks.readable_sheets([sheet])
            atlas = np.asarray(kk_blocks.stitched(kk_blocks.kit_rows(tiles.KIT_OPTIONS['pv-cause']['depthShade'], found))).astype(int)

        # scaled, the bevel blends into colours of its own, but only it is bluer than red
        rows = np.concatenate([atlas[0:16], atlas[48:80]])
        bluish = (rows[..., 2] > rows[..., 0] + 10) & (rows[..., 3] == 255)
        self.assertFalse(bluish.any(), 'the frame\'s bevel shows')


if __name__ == '__main__':
    unittest.main()
