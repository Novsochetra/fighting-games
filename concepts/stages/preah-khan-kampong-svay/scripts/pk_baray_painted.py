"""Everything the dry lake is cut from, its sample and all its other screens: runs its sixteen scripts, each of which can be run alone. The
paintings are `chatgpt/rework/baray-lake.png`, `baray-scene.png`, `baray-things.png` and the four sheets of the second order. The dust devils
are `pk_pixellab_devil.py`'s.

    ~/flux3-env/bin/python pk_baray_painted.py
"""
from runpy import run_module

PARTS = (
    *('sky', 'evening', 'bed', 'isle', 'mud_ends', 'boat', 'water', 'shallows', 'bank', 'bank_ends', 'last_pool'),
    *('egrets', 'laps', 'stage', 'landing', 'tower_stones'),
)

for part in PARTS:
    run_module(f'pk_baray_painted_{part}', run_name='__main__')
