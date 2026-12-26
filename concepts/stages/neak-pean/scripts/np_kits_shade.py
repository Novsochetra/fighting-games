"""The shapes of Neak Pean's shaded tile kit, `np-drain`: `kit-` (the autotile atlas), `mat-` (its long runs) and `fill-` (the wall, laid in the world).

Only the shapes are drawn here, stone by stone; every number is seeded, so a run gives the same ones again. What is
seen in them, and the wall at the back of the halls (`np-drain-back`), is the painting's: `np_zone_conduit_kit.py`
lays it, and is called here at once, so that no run leaves the drawn stones in the game.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_kits_shade.py
"""
from PIL import Image

import np_kit_shade_drain as drain
import np_zone_conduit_kit as painted
from np_art import save
from np_kit_shade_atlas import atlas, mat
from np_kit_shade_matter import on_ramps


def shapes():
    kit = drain.kit()
    for part, picture in {'kit': atlas(kit), 'mat': mat(kit), 'fill': kit['fill']}.items():
        save(Image.fromarray(on_ramps(picture, drain.RAMPS)), f'{part}-np-drain.png')


if __name__ == '__main__':
    shapes()
    for name, picture in painted.build().items():
        save(picture, f'{name}.png')
