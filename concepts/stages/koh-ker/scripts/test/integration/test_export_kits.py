import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import export_kits  # noqa: E402

NAMES = ['kk-road', 'kk-moat', 'kk-tier', 'kk-top']


def made_kits(names=None):
    named = [(i, name) for i, name in enumerate(NAMES) if not names or name in names]

    return {name: Image.new('RGBA', (128, 128), (i * 40, 80, 60, 255)) for i, name in named}


class ExportKitsTest(unittest.TestCase):
    def test_the_four_kits_and_nothing_else_go_into_the_backdrop(self):
        with tempfile.TemporaryDirectory() as game, mock.patch.object(export_kits.kk_kits, 'kits', side_effect=made_kits):
            export_kits.write_kits(game)
            written = sorted(path.relative_to(game).as_posix() for path in Path(game).rglob('*') if path.is_file())

        self.assertEqual(written, sorted(f'assets/backdrops/koh-ker/kit-{name}.png' for name in NAMES))

    def test_a_named_kit_is_written_alone_and_whole(self):
        with tempfile.TemporaryDirectory() as game, mock.patch.object(export_kits.kk_kits, 'kits', side_effect=made_kits):
            export_kits.write_kits(game, ['kk-tier'])
            folder = Path(game) / 'assets/backdrops/koh-ker'
            written = [path.name for path in folder.iterdir()]
            atlas = Image.open(folder / 'kit-kk-tier.png')
            atlas.load()

        self.assertEqual(written, ['kit-kk-tier.png'])
        self.assertEqual((atlas.size, atlas.getpixel((0, 0))), ((128, 128), (80, 80, 60, 255)))


if __name__ == '__main__':
    unittest.main()
