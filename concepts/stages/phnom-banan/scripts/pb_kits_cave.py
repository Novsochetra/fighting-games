"""Phnom Banan's kits for The Deep and the hilltop, `pb-deep` and `pb-summit`, which their zones paint over whole: `kit-` (the
autotile atlas), `mat-` (its long runs), `fill-` (the wall, laid in the world) and `fringe-` (what hangs
under every underside). Drawn in code in the colours and the
manner of the paintings, which hold two or three stones square of each wall. Every number is seeded, so a
run gives the same pictures again.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pb_kits_cave.py [deep summit]
"""
import importlib
import sys

import numpy as np
from PIL import Image

from pb_art import save
from pb_kit_cave_atlas import atlas, mat
from pb_kit_cave_matter import on_ramps, tidied


def to_tips(fringe):
    """A fringe ends on its longest tip, as the engine keeps the tips where there is little room."""
    painted = np.flatnonzero((fringe[..., 3] > 0).any(1))

    return fringe[:painted[-1] + 1]


def build(name):
    module = importlib.import_module(f'pb_kit_{name}')
    kit = module.kit()
    pictures = dict(kit=atlas(kit), mat=mat(kit), fill=kit['fill'], fringe=to_tips(tidied(kit['fringe'])))
    for part, picture in pictures.items():
        save(Image.fromarray(on_ramps(picture, module.RAMPS)), f'{part}-pb-{name}.png')


if __name__ == '__main__':
    for one in sys.argv[1:] or ('deep', 'summit'):
        build(one)
        print(one, 'done')
