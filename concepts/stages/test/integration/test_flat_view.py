import json
import sys
import unittest
from pathlib import Path

STAGES = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STAGES))
from flat_view import is_weak  # noqa: E402

MISSIONS = (
    'phnom-da', 'sambor-prei-kuk', 'preah-khan-kampong-svay', 'beng-mealea', 'banteay-srei', 'neak-pean',
    'phnom-banan', 'banteay-chhmar',
)


class CommittedBatchesTest(unittest.TestCase):
    # a prompt that names no view at all passes through flat_view unchanged, so only this finds it
    def test_every_solid_thing_is_asked_for_flat(self):
        for mission in MISSIONS:
            batch = json.loads((STAGES / mission / 'scripts/batch1.json').read_text())
            weak = [job['name'] for job in batch if job.get('magenta') and is_weak(job['name'], job['text'])]

            self.assertEqual(weak, [], mission)


if __name__ == '__main__':
    unittest.main()
