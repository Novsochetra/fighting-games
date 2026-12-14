import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import pv_blocks  # noqa: E402
import tiles  # noqa: E402


class PaintingsTest(unittest.TestCase):
    def test_only_the_seeds_painted_are_read(self):
        with tempfile.TemporaryDirectory() as folder, mock.patch.object(pv_blocks, 'PAINTINGS', Path(folder)):
            painted = Path(folder) / 'pv-tile-edge-blocks-b_00001_.png'
            painted.touch()

            self.assertEqual(pv_blocks.paintings('pv-edge', 'blocks', pv_blocks.SHEET_SEEDS), [painted])
            self.assertEqual(pv_blocks.paintings('pv-edge', 'fringe', pv_blocks.FRINGE_SEEDS), [])


class KitChoiceTest(unittest.TestCase):
    def test_a_kit_without_a_sheet_keeps_its_strips(self):
        with mock.patch.object(pv_blocks, 'paintings', return_value=[]):
            self.assertEqual(pv_blocks.from_sheet_or_strips('pv-foot', mock.Mock(return_value='strips')), 'strips')

    def test_a_kit_with_a_sheet_is_cut_from_it(self):
        with mock.patch.object(pv_blocks, 'paintings', return_value=[Path('sheet.png')]), \
                mock.patch.object(pv_blocks, 'block_kit', return_value='sheet') as cut:
            self.assertEqual(pv_blocks.from_sheet_or_strips('pv-foot', mock.Mock()), 'sheet')

        cut.assert_called_once_with('pv-foot')

    def test_every_kit_the_stage_exports_goes_through_the_choice(self):
        with mock.patch.object(pv_blocks, 'from_sheet_or_strips', side_effect=lambda name, make: name):
            self.assertEqual(tiles.kits(), {name: name for name in tiles.KITS})


class KitSettingsTest(unittest.TestCase):
    def test_every_kit_has_its_ramps(self):
        for name in tiles.KIT_OPTIONS:
            self.assertIn(name, pv_blocks.KIT_RAMPS)

    def test_a_kit_is_cut_with_its_drawers_depth_shade(self):
        with mock.patch.object(pv_blocks.kk_blocks, 'readable_sheets', return_value=([], None)), \
                mock.patch.object(pv_blocks.kk_blocks_fringe, 'hanging_cells', return_value=None), \
                mock.patch.object(pv_blocks.kk_blocks_tone, 'matched', return_value=[]), \
                mock.patch.object(pv_blocks.kk_blocks, 'kit_rows', side_effect=RuntimeError) as rows, \
                self.assertRaises(RuntimeError):
            pv_blocks.block_kit('pv-edge', sheets=['painted'], fringes=[])

        self.assertEqual(rows.call_args.args[0], tiles.KIT_OPTIONS['pv-edge']['depthShade'])


if __name__ == '__main__':
    unittest.main()
