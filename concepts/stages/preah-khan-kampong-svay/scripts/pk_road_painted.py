"""Makes every painted picture of the Laterite Road: the locked screen before the gate, world 1152 to 1602, and the land behind the
whole road out of `road-temple` and `road-temple-parts`, and all the rest, world 0 to 1728, out of the `road-...-own` paintings.

    ~/flux3-env/bin/python pk_road_painted.py
"""
import runpy
from pathlib import Path

LOCKED_SCREEN = ('far', 'statue', 'earth', 'dike', 'roof', 'gate')
REST = ('ground', 'west', 'bridge', 'bed', 'palms', 'bank', 'things', 'grass', 'deck', 'air', 'end', 'closed')

if __name__ == '__main__':
    for part in LOCKED_SCREEN + REST:
        runpy.run_path(str(Path(__file__).with_name(f'pk_road_painted_{part}.py')), run_name='__main__')
