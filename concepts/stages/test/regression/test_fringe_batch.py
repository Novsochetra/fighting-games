import json
import sys
import unittest
from pathlib import Path

STAGES = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STAGES))
from fringe_batch import MISSIONS, jobs  # noqa: E402


class CommittedFringeBatchTest(unittest.TestCase):
    def test_each_committed_batch_is_what_the_script_writes(self):
        for mission in MISSIONS:
            # compared as data, as Prettier re-indents the committed file for the repo's format check
            committed = json.loads((STAGES / mission / 'scripts/batch-fringe.json').read_text())

            self.assertEqual(committed, jobs(mission), mission)


if __name__ == '__main__':
    unittest.main()
