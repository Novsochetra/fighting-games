import json
import sys
import unittest
from pathlib import Path

STAGES = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STAGES))
from fringe_batch import MISSIONS, jobs  # noqa: E402
from fringe_retry import STARTS  # noqa: E402

OTHER_BATCHES = ('batch1.json', 'batch2.json', 'batch-blocks.json')


def seeds_in(mission, batch):
    path = STAGES / mission / 'scripts' / batch

    return {job['seed'] for job in json.loads(path.read_text())} if path.exists() else set()


class FringeBatchTest(unittest.TestCase):
    def test_no_fringe_seed_is_taken_by_another_batch(self):
        for mission in MISSIONS:
            seeds = [job['seed'] for job in jobs(mission)]
            taken = set().union(*(seeds_in(mission, batch) for batch in OTHER_BATCHES))

            self.assertEqual(len(set(seeds)), len(seeds), mission)
            self.assertFalse(set(seeds) & taken, mission)

    def test_two_missions_in_one_run_keep_their_own_words(self):
        first = jobs('phnom-da')
        second = jobs('sambor-prei-kuk')

        self.assertTrue(second[0]['name'].startswith('sp-'))
        self.assertNotEqual(first[0]['text'], second[0]['text'])

    def test_a_kit_with_nothing_under_it_gets_no_fringe(self):
        names = [job['name'] for job in jobs('phnom-da')]

        self.assertIn('pd-tile-cave-fringe-b', names)
        self.assertNotIn('pd-tile-summit-fringe', names)

    def test_the_strip_hangs_from_a_bare_top_edge(self):
        text = jobs('koh-ker')[0]['text']

        self.assertIn('hangs down from that edge', text)
        self.assertIn('nothing grows up from the top edge', text)
        self.assertIn('a thin band of packed rust-red laterite earth', text)

    def test_a_kit_still_without_a_fringe_starts_from_a_first_seed_of_its_own_mission(self):
        for mission, starts in STARTS.items():
            made = {job['name']: job for job in jobs(mission)}

            for kit, kit_starts in starts.items():
                for start, seeds in zip(kit_starts, (('-e', '-f'), ('-g', '-h'))):
                    self.assertIn(start, made, mission)
                    self.assertRegex(start, r'-fringe(-b)?$', 'a start is a first-round seed')

                    for seed in seeds:
                        started = made[f'{MISSIONS[mission][0]}-tile-{kit}-fringe{seed}']
                        self.assertEqual(started['init'], f'{start}_00001_.png')


if __name__ == '__main__':
    unittest.main()
