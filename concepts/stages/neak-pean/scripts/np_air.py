"""Every picture Neak Pean's air plays, into `assets/backdrops/neak-pean/fx/`, all named `air-...`
so none is one of the flood's sheets. `np_air_light.py` draws the light (the smoke is `np_small_yard.py`'s), `np_air_water.py`
the ring under a leaping fish, `np_air_life.py` the swimmers, `np_small_critters.py` the insects, leaves and
the leaping carp, and
`np_air_far.py` the haze, the sun's dashes on the far water and a flame's amber on the water under it. The birds, which also
stand about the road, are `np_air_birds.py`'s own run.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_air.py [sheet folder]
"""
import sys
from pathlib import Path

import np_air_far
import np_air_life
import np_air_light
import np_air_water
import np_small_critters
from np_art import save, sheet


PARTS = {'light': np_air_light, 'far': np_air_far, 'water': np_air_water, 'life': np_air_life, 'small': np_small_critters}


def main(sheets=None):
    count = 0
    for part, maker in PARTS.items():
        made = maker.build()
        count += len(made)
        for name, one in made.items():
            save(one, f'fx/{name}.png')

        if sheets:
            sheet(list(made.values()), Path(sheets) / f'air-{part}.png', scale=2, across=12, back=(30, 52, 60))

    print(count, 'pictures')


if __name__ == '__main__':
    main(*sys.argv[1:])
