"""The Fallen Galleries out of ChatGPT's paintings: runs its parts, each of which saves its own pictures to the game, lays them on
a sheet for each camera as the zone's dress lists do, and checks those sheets.

    ~/flux3-env/bin/python pk_hall_painted.py                  # all of it
    ~/flux3-env/bin/python pk_hall_painted.py door gable 599   # some parts, and the sheets of some cameras
    ~/flux3-env/bin/python pk_hall_painted.py check            # no part, only the sheets and their checks
"""
import sys
from runpy import run_module

from pk_hall_painted_sheet import CAMERAS, sheets

# the sky, which the way down shows too, the fall and the landing, the split tower, the court, the last tower and the gate; then
# the light, what falls and its dust
PARTS = ('sky', 'fall', 'landing', 'west', 'vault', 'jars', 'court', 'tower', 'halls', 'roofs', 'ground', 'hoist', 'chunks',
         'door', 'gable', 'east', 'last', 'gate', 'road', 'light', 'glow', 'shown', 'steps', 'fallen',
         'dust')


def run(part):
    print(f'-- {part}')
    run_module(f'pk_hall_painted_{part}', run_name='__main__')


def main(asked):
    cameras = [int(one) for one in asked if one.isdecimal()]
    parts = [one for one in asked if not one.isdecimal()]
    if unknown := set(parts) - {*PARTS, 'check'}:
        raise SystemExit(f'{", ".join(sorted(unknown))}: the parts are {", ".join(PARTS)}, or check')
    for part in [part for part in PARTS if part in (parts or PARTS)]:
        run(part)

    sheets(cameras or CAMERAS)


if __name__ == '__main__':
    main(sys.argv[1:])
