import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from fringe_batch import band_of, fringe_sheet, fringe_words, started_jobs  # noqa: E402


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



class StartedJobsTest(unittest.TestCase):
    def test_each_strength_paints_its_own_twin_from_the_one_start(self):
        made = started_jobs('kk-tile-moat-fringe', 17030, 'kk-tile-tier-fringe-b', (('-e', 0.6), ('-f', 0.75)), 'text')

        self.assertEqual([one['name'] for one in made], ['kk-tile-moat-fringe-e', 'kk-tile-moat-fringe-f'])
        self.assertEqual([one['seed'] for one in made], [17030, 17031])
        self.assertEqual({one['init'] for one in made}, {'kk-tile-tier-fringe-b_00001_.png'})
        self.assertEqual([one['denoise'] for one in made], [0.6, 0.75])


if __name__ == '__main__':
    unittest.main()
