import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from fringe_retry import SOD, STONE, bare, retry_words  # noqa: E402

FRINGE = {'hang': 'broken stone teeth and moss', 'ground': 'laterite masonry', 'palette': 'red', 'light': 'dawn'}


class FringeRetryTest(unittest.TestCase):
    def test_words_lose_their_own_what_hangs_opening(self):
        self.assertEqual(bare('what hangs under the stone: beards of moss'), 'beards of moss')
        self.assertEqual(bare('what hangs under an earth bank, tree roots'), 'tree roots')
        self.assertEqual(bare('tree roots'), 'tree roots')

    def test_stone_asks_for_stubs_far_apart_and_no_course(self):
        hang = retry_words(FRINGE, STONE)['hang']

        self.assertIn('a few short broken stubs of it far apart', hang)
        self.assertIn('no course of blocks', hang)
        self.assertIn('broken stone teeth and moss dangling down', hang)

    def test_sod_asks_for_the_roots_alone(self):
        hang = retry_words(FRINGE, SOD)['hang']

        self.assertIn('only roots', hang)
        self.assertIn('no grass at all', hang)

    def test_every_second_wording_bans_a_scene(self):
        for kind in (STONE, SOD):
            self.assertIn('no background, no trees, no sky', retry_words(FRINGE, kind)['hang'])


if __name__ == '__main__':
    unittest.main()
