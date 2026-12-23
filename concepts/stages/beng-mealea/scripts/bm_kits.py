"""Beng Mealea's seven tile kits, each three pictures drawn stone by stone from a seed:
`kit-bm-<kit>.png` (the 128 x 176 autotile atlas), `fill-bm-<kit>.png` (the wall, laid in the world
and never cut into cells) and `fringe-bm-<kit>.png` (what hangs under every underside).

    ~/flux3-env/bin/python bm_kits.py bank cause          # into the game
    ~/flux3-env/bin/python bm_kits.py cause --look DIR    # a test ground from it, to look at, only

A kit is a module `bm_kit_<kit>.py` with its ramps (from bm_inks) and a `kit()`; bm_kit_trial.py is
one to start from.
"""
import argparse
import importlib
from pathlib import Path

import numpy as np
from PIL import Image

from bm_art import labelled, save, sheet
from bm_kit_atlas import atlas
from bm_kit_preview import ground

KITS = ('bank', 'cause', 'deck', 'rubble', 'roof', 'pass', 'heap')


def ramps_of(module):
    return [value for value in vars(module).values() if isinstance(value, np.ndarray) and value.shape[1:] == (3,)]


def in_ramps(picture, ramps):
    """The solid pixels on the kit's own ramps again, where a soft shade was laid over one."""
    pixels = np.asarray(picture).copy()
    colours = np.unique(np.concatenate(ramps), axis=0)
    solid = pixels[..., 3] == 255
    away = np.abs(pixels[solid][:, None, :3] - colours[None]).sum(-1)
    pixels[solid, :3] = colours[away.argmin(1)]

    return Image.fromarray(pixels)


def hanging(fringe):
    """A fringe down to its lowest tip, without the specks that hold on to nothing."""
    out = fringe.copy()
    labels, count = labelled(out[..., 3] > 0)
    for label in range(1, count + 1):
        rows, columns = np.nonzero(labels == label)
        inside = columns.min() > 0 and columns.max() < out.shape[1] - 1
        if inside and rows.min() > 5:
            out[labels == label] = 0

    painted = np.flatnonzero((out[..., 3] > 0).any(1))

    return Image.fromarray(out[:painted[-1] + 1])


def pictures_of(parts, ramps):
    # a fringe cut from a picture of its own road is whole already (bm_kit_grounds.py)
    fringe = parts['fringe'] if isinstance(parts['fringe'], Image.Image) else hanging(parts['fringe'])

    return dict(kit=in_ramps(atlas(parts), ramps), fill=Image.fromarray(parts['fill']), fringe=fringe)


def build(name, look=None):
    module = importlib.import_module(f'bm_kit_{name}')
    pictures = pictures_of(module.kit(), ramps_of(module))
    if look:
        return sheet([(name, ground(pictures, module.SHADE))], Path(look) / f'{name}.png', scale=3)

    for part, picture in pictures.items():
        save(picture, f'backdrops/beng-mealea/{part}-bm-{name}.png', soft=True)

    return name


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('kits', nargs='*', default=KITS)
    parser.add_argument('--look', help='a folder for the test ground, instead of the game')
    asked = parser.parse_args()
    for kit in asked.kits:
        print(build(kit, asked.look))
