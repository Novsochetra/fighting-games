import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from sheets import block_sheet, fringe_sheet, saved  # noqa: E402

import kk_blocks  # noqa: E402
import kk_blocks_pieces  # noqa: E402
import kk_kits  # noqa: E402
from kk_blocks_preview import preview  # noqa: E402


class BlockKitTest(unittest.TestCase):
    def test_a_sheet_cuts_into_a_whole_atlas(self):
        with tempfile.TemporaryDirectory() as folder:
            atlas = kk_blocks.block_kit('tier', saved(block_sheet(), folder), Path(folder) / 'no-twin.png')

        alpha = np.asarray(atlas)[..., 3]
        self.assertEqual(atlas.size, (128, 128))
        self.assertTrue((alpha[16:48] == 255).all(), 'fill and deep rows are solid')
        self.assertTrue((alpha[112:128] == 255).all(), 'the back row is solid')
        self.assertEqual(preview(atlas, scale=1).size, (24 * 16, 10 * 16))

    def test_a_sheet_the_cutter_cannot_read_leaves_the_kit_to_its_twin(self):
        with tempfile.TemporaryDirectory() as folder:
            unreadable = saved(block_sheet(bar=None), folder)
            twin = Path(folder) / 'twin.png'
            block_sheet().save(twin)
            atlas = kk_blocks.block_kit('moat', unreadable, twin)

        self.assertEqual(atlas.size, (128, 128))

    def test_a_kit_with_only_its_second_seed_is_cut_from_it(self):
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(kk_blocks, 'PAINTINGS', Path(folder)), \
                mock.patch.object(kk_blocks_pieces, 'PAINTINGS', Path(folder)):
            block_sheet().save(Path(folder) / 'kk-tile-moat-blocks-b_00001_.png')

            self.assertTrue(kk_blocks.has_sheet('moat'))
            self.assertEqual(kk_blocks.block_kit('moat').size, (128, 128))

    def test_a_kit_hangs_its_own_fringe_painting_under_its_undersides(self):
        def hang_row(fringe, seed='-c'):
            with tempfile.TemporaryDirectory() as folder, mock.patch.object(kk_blocks, 'PAINTINGS', Path(folder)), \
                    mock.patch.object(kk_blocks_pieces, 'PAINTINGS', Path(folder)):
                block_sheet().save(Path(folder) / 'kk-tile-moat-blocks_00001_.png')
                if fringe:
                    fringe.save(Path(folder) / f'kk-tile-moat-fringe{seed}_00001_.png')

                return np.asarray(kk_blocks.block_kit('moat'))[80:96]

        from_sheet = hang_row(None)
        self.assertTrue((from_sheet[-4:, :, 3] == 255).all(), 'the block sheet\'s strip is solid')
        for seed in ('', '-b', '-c', '-d', '-e', '-f'):
            self.assertTrue((hang_row(fringe_sheet(), seed)[-4:, :, 3] == 0).any(), f'seed {seed or "plain"} is read')
        self.assertTrue((hang_row(fringe_sheet(hanging=False)) == from_sheet).all(), 'a course is left out')

    def test_a_kit_without_a_sheet_keeps_batch_ones_strips(self):
        strips = mock.Mock(return_value='strips')
        with mock.patch.object(kk_blocks, 'has_sheet', return_value=False):
            self.assertEqual(kk_kits.from_sheet_or_strips('kk-road', strips), 'strips')

    def test_a_kit_with_a_sheet_is_cut_from_it(self):
        with mock.patch.object(kk_blocks, 'has_sheet', return_value=True), \
                mock.patch.object(kk_blocks, 'block_kit', return_value='sheet') as cut:
            self.assertEqual(kk_kits.from_sheet_or_strips('kk-moat', mock.Mock()), 'sheet')

        cut.assert_called_once_with('moat')


if __name__ == '__main__':
    unittest.main()
