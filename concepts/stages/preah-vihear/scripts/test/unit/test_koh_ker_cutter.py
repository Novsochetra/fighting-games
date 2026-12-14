import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import ramps  # noqa: E402
from koh_ker_cutter import HERE, KOH_KER, imported, named_alike  # noqa: E402


class KohKerCutterTest(unittest.TestCase):
    def test_the_modules_both_stages_name_alike_are_found(self):
        alike = named_alike(KOH_KER)

        self.assertTrue({'kit_cells', 'ramps'} <= alike)
        self.assertFalse({'kk_blocks', 'pv_cut', 'pv_blocks'} & alike)

    def test_koh_ker_modules_get_koh_kers_own_and_preah_vihear_keeps_its_own(self):
        own_path = list(sys.path)

        (kk_kits,) = imported(['kk_kits'])

        self.assertEqual(Path(kk_kits.ramp.__code__.co_filename).parent, KOH_KER)
        self.assertIs(sys.modules['ramps'], ramps)
        self.assertEqual(Path(sys.modules['ramps'].__file__).parent, HERE)
        self.assertEqual(sys.path, own_path)


if __name__ == '__main__':
    unittest.main()
