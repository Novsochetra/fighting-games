import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from kits import kit_folder  # noqa: E402

import export_kit_dress  # noqa: E402

GAME = Path(__file__).resolve().parents[6] / 'apps/web/games/steel-and-dust'
BACKDROP = GAME / 'assets/backdrops/koh-ker'


def written_by(game):
    backdrop = export_kit_dress.backdrop_of(game)
    with mock.patch.object(export_kit_dress, 'save') as save, \
            mock.patch.object(export_kit_dress.kk_under, 'KITS', backdrop):
        export_kit_dress.write_kit_dress(game)

    return sorted(call.args[1].relative_to(backdrop).with_suffix('').as_posix() for call in save.call_args_list)


class ShippedDressTest(unittest.TestCase):
    # the dressing cut from the kits drifted when the kits were cut again and it was not: the road's
    # earth over the moat bank stayed brown beside the red laterite, the Summit's piers stayed pale
    def test_every_piece_cut_from_the_kits_is_shipped_as_the_shipped_kits_cut_it(self):
        with mock.patch.object(export_kit_dress.kk_under, 'KITS', BACKDROP):
            made = export_kit_dress.kit_dress(BACKDROP)

        for name, piece in made.items():
            with self.subTest(name):
                shipped = np.asarray(Image.open(BACKDROP / f'{name}.png').convert('RGBA')).astype(int)
                cut = np.asarray(piece.convert('RGBA')).astype(int)
                self.assertEqual(shipped.shape, cut.shape)
                self.assertLess(np.abs(shipped - cut).mean(), 0.5, f'{name}: run export_kit_dress.py')


class WriteKitDressTest(unittest.TestCase):
    def test_the_kit_pieces_and_nothing_else_go_into_the_backdrop(self):
        with tempfile.TemporaryDirectory() as game:
            kit_folder(Path(game) / 'assets/backdrops/koh-ker')
            written = written_by(game)

        self.assertIn('dress/moat-bank', written)
        self.assertIn('dress/top-edge-r', written)
        self.assertIn('decks/kkRoofSlab', written)
        self.assertIn('back-core', written)
        self.assertFalse([name for name in written if name.startswith('kit-') or 'shaft' in name])

    def test_a_piece_the_kits_leave_as_it_was_is_not_written_again(self):
        with tempfile.TemporaryDirectory() as game:
            backdrop = kit_folder(Path(game) / 'assets/backdrops/koh-ker')
            with mock.patch.object(export_kit_dress.kk_under, 'KITS', backdrop):
                export_kit_dress.write_kit_dress(game)

            Image.new('RGBA', (2, 2)).save(backdrop / 'dress/top-niche.png')
            written = written_by(game)

        self.assertEqual(written, ['dress/top-niche'])


if __name__ == '__main__':
    unittest.main()
