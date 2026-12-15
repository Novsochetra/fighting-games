"""Koh Ker's modules (`concepts/stages/koh-ker/scripts/`), its block-sheet cutter above all, loaded
for Preah Vihear's kits (`pv_blocks.py`).

Both stages keep modules of one name (`kit_cells`, `ramps`, …) that differ: a module of Koh Ker's is
imported with Koh Ker's own, and Preah Vihear's are put back after, so each stage's code keeps its own.
"""
import importlib
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
KOH_KER = HERE.parents[1] / 'koh-ker/scripts'


def named_alike(folder):
    return {path.stem for path in folder.glob('*.py')} & {path.stem for path in HERE.glob('*.py')}


def imported(names, folder=KOH_KER):
    alike = named_alike(folder) | named_alike(KOH_KER)
    own = {name: sys.modules.pop(name) for name in alike if name in sys.modules}
    own_path = list(sys.path)

    sys.path.insert(0, str(KOH_KER))
    sys.path.insert(0, str(folder))
    try:
        return [importlib.import_module(name) for name in names]
    finally:
        sys.path[:] = own_path
        for name in alike:
            sys.modules.pop(name, None)
        sys.modules.update(own)
