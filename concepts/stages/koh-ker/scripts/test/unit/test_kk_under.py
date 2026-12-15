import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kits import MOSS, STONES, kit_folder  # noqa: E402

import kk_under  # noqa: E402


class StoneTest(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        patched = mock.patch.object(kk_under, 'KITS', kit_folder(self.folder.name))
        patched.start()
        self.addCleanup(patched.stop)
        self.addCleanup(self.folder.cleanup)

    def test_a_share_picks_the_fills_stone_by_brightness(self):
        dark, light = kk_under.stone('kk-top', 0), kk_under.stone('kk-top', 1)

        self.assertEqual(dark, tuple(int(channel * 0.5) for channel in STONES['kk-top']))
        self.assertGreater(sum(light), sum(kk_under.stone('kk-top', 0.8)))
        self.assertGreater(sum(kk_under.stone('kk-top', 0.8)), sum(dark))

    def test_the_lip_is_read_from_its_own_first_rows(self):
        lip = np.array(kk_under.stone('kk-tier', 0.5, kk_under.LIP), float)

        self.assertAlmostEqual(lip[0] / lip[1], MOSS[0] / MOSS[1], places=1)

    def test_each_kit_is_read_from_its_own_atlas(self):
        moat, top = kk_under.stone('kk-moat', 0.5), kk_under.stone('kk-top', 0.5)

        self.assertNotEqual(moat, top)
        self.assertAlmostEqual(moat[0] / moat[2], STONES['kk-moat'][0] / STONES['kk-moat'][2], places=1)


if __name__ == '__main__':
    unittest.main()
