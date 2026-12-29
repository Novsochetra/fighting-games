"""Every picture Phnom Banan's air and water are drawn from, into `assets/backdrops/phnom-banan/fx/`:
the engine's water sheets under their own names (pb_air_water.py, pb_air_marks.py, pb_air_floor.py,
the glints and caustics of pb_air_glow.py, the minnows of pb_air_life.py) and ours, all named `air-`:
light (pb_air_glow.py), falls and drips (pb_air_fall.py), small life (pb_air_life.py).

    cd concepts/stages/phnom-banan/scripts
    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pb_air.py [sheet folder]
"""
import sys
from pathlib import Path

import pb_air_fall
import pb_air_floor
import pb_air_glow
import pb_air_life
import pb_air_marks
import pb_air_water
from pb_art import save, sheet

PARTS = {'water': pb_air_water, 'marks': pb_air_marks, 'floor': pb_air_floor, 'glow': pb_air_glow,
         'fall': pb_air_fall, 'life': pb_air_life}


def main(sheets=None):
    count = 0
    for part, maker in PARTS.items():
        made = maker.build()
        count += len(made)
        for name, one in made.items():
            save(one, f'fx/{name}.png')

        if sheets:
            small = [one for one in made.values() if one.width < 200]
            if small:
                sheet(small, Path(sheets) / f'sheet-{part}.png', scale=3, across=12, back=(96, 112, 100))

    print(count, 'pictures')


if __name__ == '__main__':
    main(*sys.argv[1:])
