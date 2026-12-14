import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from fringe_batch import band_of, fringe_sheet, fringe_words  # noqa: E402


class FringeWordsTest(unittest.TestCase):
    def test_words_that_already_say_what_hangs_are_not_said_twice(self):
        text = fringe_sheet(fringe_words('road', {'hang': 'what hangs under the earth: roots', 'light': 'dawn'}, None))

        self.assertEqual(text.count('what hangs'), 1)

    def test_the_band_is_the_kits_own_material_first(self):
        self.assertEqual(band_of({'mat': 'laterite', 'ground': 'a ruined temple', 'border': 'cobbles'}, ''), 'laterite')
        self.assertEqual(band_of({'ground': 'a ruined temple', 'border': 'cobbles'}, ''), 'a ruined temple')
        self.assertEqual(band_of({'border': 'cobbles'}, ''), 'cobbles')

    def test_without_a_material_the_band_is_what_the_fringe_hangs_under(self):
        self.assertEqual(band_of({}, 'what hangs under an old stone lintel: moss'), 'an old stone lintel')
        self.assertEqual(band_of({}, 'joist ends and gourds'), 'the floor it hangs under')


if __name__ == '__main__':
    unittest.main()
