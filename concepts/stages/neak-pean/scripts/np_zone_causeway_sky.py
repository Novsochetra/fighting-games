"""The Drowned Causeway's sky and still lake (`cw-plate`; `cw-plate-first` is the same painting in the light the
ride ends in, which the landing keeps till its tree is left behind), the far islets (`cw-far`), and the temple
island as the road nears it: `cw-isle-a` small and pale, the Gallop's last, then `cw-isle-1` to `-7`, each
a little larger and clearer. Each comes in over the one before while that one still stands, so the island
is never gone; the tower keeps one column, and slides into the gate arch where the second fight is held.

The camera stands at k into the zone. A layer's column is on the screen at `column - (k + 534) * parallax`;
the camera rests at k = 59, 427 and 769.
Run: PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_causeway_sky.py"""
import sys

import numpy as np
from PIL import Image

from np_art import CACHE, graded, painting, save
from np_fit import folded
from np_layers_water_kit import aired, blank, mirrored
from np_layers_water_shore import CAUSEWAY_HORIZON
from np_layers_water_things import island, islet
from np_zone_causeway_air import AIR, glints, strokes
from np_zone_causeway_calm import MORNING, RIDE, deepened, washed

# the painted sky cut `PAINTED` wide; of it `WIDE` columns from LEFT on, its water from the row SHORE down
PAINTED, WIDE, LEFT, SHORE = 640, 448, 60, 200

TOWER = 497
# (width of the painting it is cut from, the row of its waterline, how much of the air lies over it)
STAGES = [(275, 109, 0.44), (290, 114, 0.43), (312, 116, 0.43), (336, 118, 0.43), (360, 120, 0.43), (380, 122, 0.44),
          (400, 123, 0.45)]
# how much of its painted colour the island keeps in the morning's air
NEARER = 0.72


def cut_island(width):
    """The painted island `width` wide, kept beside Pixelize's pictures: clearing it takes long."""
    done = CACHE / f'cw-island-{width}.png'
    if not done.exists():
        island(width).save(done)

    return Image.open(done).convert('RGBA')


def placed(canvas, things, seed):
    """Every reflection first, then every thing, farthest first."""
    for piece, x, line, share, deep in things:
        strokes(canvas, piece, x, line, share, deep, seed)

    for piece, x, line, *_ in things:
        canvas.alpha_composite(piece, (max(x, 0), line - piece.height), (max(-x, 0), 0))
        glints(canvas, x - 8, x + piece.width + 8, line, seed + x)

    return folded(canvas, 40)


def far_off():
    """Small and pale in the morning's haze, low on the horizon, just as the Gallop leaves it, and in the
    colours of the next step, or the island turns grey at once as that comes in."""
    piece = aired(graded(cut_island(260), saturation=NEARER), AIR, 0.45, 28)

    return placed(blank(450), [(piece, 270, 105, 0.42, 34)], 11)


def nearer(width, line, share):
    """The same island a little nearer: its shade a jade grey, its colours held back, so it lies
    behind whatever stands on the road."""
    piece = aired(graded(cut_island(width), saturation=NEARER), AIR, share, 28)
    left = TOWER - round(115 / 430 * width)

    return placed(blank(784), [(piece, left, line, 0.34, 56)], 12)


def opaque_picture(pixels):
    opaque = Image.fromarray(np.clip(pixels, 0, 255).round().astype(np.uint8)).convert('RGBA')

    return folded(opaque, 32)


def plate(light=MORNING):
    """The painted morning over the lake (`np-sky-edge`), its line of palms on the horizon."""
    painted = np.asarray(painting('sky-edge', PAINTED, 40, keyed=False).convert('RGB')).astype(float)
    window = painted[:, LEFT:LEFT + WIDE]
    sky, lake = window[SHORE - CAUSEWAY_HORIZON:SHORE], window[SHORE:]

    return opaque_picture(np.concatenate([washed(sky, light), deepened(lake, light)]))


def islets():
    """Far wooded ground at the sides, never behind the raft."""
    things = [
        (aired(mirrored(islet(260)), AIR, 0.58), 452, 99, 0.5, 14),
        (aired(graded(islet(384), saturation=0.7), AIR, 0.56, 24), 56, 106, 0.42, 24),
    ]

    return placed(blank(582), things, 14)


if __name__ == '__main__':
    pictures = {'cw-plate': lambda: plate().convert('RGB'), 'cw-plate-first': lambda: plate(RIDE).convert('RGB'),
                'cw-isle-a': far_off, 'cw-far': islets}
    for number, stage in enumerate(STAGES, 1):
        pictures[f'cw-isle-{number}'] = lambda stage=stage: nearer(*stage)

    wanted = sys.argv[1:]
    for name, paint in pictures.items():
        if not wanted or name in wanted:
            print(save(paint(), f'{name}.png'))
