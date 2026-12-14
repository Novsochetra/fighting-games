import sys
import tempfile
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import pv_blocks  # noqa: E402
from koh_ker_cutter import KOH_KER, imported  # noqa: E402
from ramps import ramp  # noqa: E402

sheets, kk_blocks_preview = imported(['sheets', 'kk_blocks_preview'], KOH_KER / 'test')


def drawn(image, folder, name):
    path = Path(folder) / f'{name}.png'
    image.save(path)

    return path


class BlockKitTest(unittest.TestCase):
    def test_a_drawn_sheet_cuts_into_a_whole_atlas_in_the_kits_colours(self):
        with tempfile.TemporaryDirectory() as folder:
            atlas = pv_blocks.block_kit('pv-cause', [drawn(sheets.block_sheet(), folder, 'sheet')], fringes=[])

        values = np.asarray(atlas).astype(int)
        self.assertEqual(atlas.size, (128, 128))
        self.assertTrue((values[16:48, :, 3] == 255).all(), 'fill and deep rows are solid')
        self.assertTrue((values[112:128, :, 3] == 255).all(), 'the back row is solid')
        self.assertEqual(kk_blocks_preview.preview(atlas, scale=1).size, (24 * 16, 10 * 16))

        floor = ramp(*pv_blocks.KIT_RAMPS['pv-cause']).sum(axis=1).min()
        solid = values[..., 3] > 0
        self.assertGreaterEqual(values[solid][:, :3].sum(axis=1).min(), floor, 'nothing under the kit\'s floor')

    def test_a_sheet_the_cutter_cannot_read_leaves_the_kit_to_its_twin(self):
        with tempfile.TemporaryDirectory() as folder:
            unreadable = drawn(sheets.block_sheet(bar=None), folder, 'unreadable')
            twin = drawn(sheets.block_sheet(), folder, 'twin')
            atlas = pv_blocks.block_kit('pv-edge', [unreadable, twin], fringes=[])

        self.assertEqual(atlas.size, (128, 128))

    def test_the_kits_own_fringe_painting_hangs_under_its_undersides(self):
        def hang_row(fringes):
            with tempfile.TemporaryDirectory() as folder:
                sheet = drawn(sheets.block_sheet(), folder, 'sheet')
                paths = [drawn(fringe, folder, f'fringe-{i}') for i, fringe in enumerate(fringes)]

                return np.asarray(pv_blocks.block_kit('pv-foot', [sheet], paths))[80:96]

        from_sheet = hang_row([])
        self.assertTrue((from_sheet[-4:, :, 3] == 255).all(), 'the block sheet\'s strip is solid')
        self.assertTrue((hang_row([sheets.fringe_sheet()])[-4:, :, 3] == 0).any(), 'the fringe painting hangs')
        self.assertTrue((hang_row([sheets.fringe_sheet(hanging=False)]) == from_sheet).all(), 'a course is left out')


if __name__ == '__main__':
    unittest.main()
