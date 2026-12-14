import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kits import kit_folder  # noqa: E402

import export_kit_dress  # noqa: E402
from kk_under import LIP, stone  # noqa: E402


class StoneOfTheKitTest(unittest.TestCase):
    # niches, drains, sockets and dentils were drawn in the batch 1 ramps' bleached and honey, so
    # when the top kit was cut again in olive slate the Summit kept pale frames and sills on it
    @classmethod
    def setUpClass(cls):
        cls.folder = tempfile.TemporaryDirectory()
        kits = kit_folder(cls.folder.name)
        with mock.patch.object(export_kit_dress.kk_under, 'KITS', kits):
            cls.made = export_kit_dress.kit_dress(kits)
            cls.lit = {kit: stone(kit, 0.8) for kit in ('kk-tier', 'kk-top')}
            cls.sill = {kit: stone(kit, 0.97, LIP) for kit in ('kk-tier', 'kk-top')}
            cls.top_lip = stone('kk-top', 0.5, LIP)

    @classmethod
    def tearDownClass(cls):
        cls.folder.cleanup()

    def pixel(self, name, spot):
        return self.made[f'dress/{name}'].getpixel(spot)[:3]

    def test_niches_and_drains_are_framed_in_their_walls_stone(self):
        for name, kit, spot in (('top-niche', 'kk-top', (13, 17)), ('top-niche-nest', 'kk-top', (17, 15)),
                                ('top-drain', 'kk-top', (0, 15)), ('tier-niche', 'kk-tier', (13, 17)),
                                ('tier-drain', 'kk-tier', (0, 15))):
            with self.subTest(name):
                self.assertEqual(self.pixel(name, spot), self.lit[kit])

    def test_sockets_sit_on_a_sill_of_their_walls_stone(self):
        self.assertEqual(self.pixel('top-socket', (0, 9)), self.top_lip)
        self.assertEqual(self.pixel('tier-socket-a', (0, 8)), self.sill['kk-tier'])
        self.assertEqual(self.pixel('tier-socket-b', (3, 7)), self.lit['kk-tier'])

    def test_dentils_are_the_kits_stone_lit_by_its_lip(self):
        for kit, name in (('kk-top', 'top-dentils'), ('kk-tier', 'tier-dentils')):
            with self.subTest(name):
                self.assertEqual(self.pixel(name, (1, 1)), self.lit[kit])
                self.assertEqual(self.pixel(name, (0, 0)), self.sill[kit])


if __name__ == '__main__':
    unittest.main()
