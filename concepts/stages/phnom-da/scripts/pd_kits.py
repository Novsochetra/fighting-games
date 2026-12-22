"""Phnom Da's six tile kits: `kit-pd-<zone>.png` (the 128 x 176 autotile atlas), `fill-pd-<zone>.png`
(the wall, laid in the world and never cut into cells) and `fringe-pd-<zone>.png` (the teeth under
every underside); a zone may have `top-pd-<zone>.png`, its turf laid by the world's columns.

The six are drawn here, stone by stone, in the colours and the manner of the block paintings
(`pd-tile-<zone>-blocks`, `-fringe`): those hold about three stones square of each wall, which shows
as a pattern on a road. Every number is seeded, so a run gives the same pictures again.

    ~/flux3-env/bin/python pd_kits.py [fields village cut cave terrace court]
"""
import importlib
import sys

import numpy as np
from PIL import Image

from pd_art import labelled, save
from pd_kit_atlas import atlas

ZONES = ('fields', 'village', 'cut', 'cave', 'terrace', 'court')


def in_ramps(picture, module):
    """The solid pixels on the kit's own ramps again, where a soft shade was laid over one."""
    pixels = np.asarray(picture).copy()
    ramps = [value for value in vars(module).values() if isinstance(value, np.ndarray) and value.shape[1:] == (3,)]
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


def build(zone):
    module = importlib.import_module(f'pd_kit_{zone}')
    parts = module.kit()
    save(in_ramps(atlas(parts), module), f'kit-pd-{zone}.png')
    save(Image.fromarray(parts['fill']), f'fill-pd-{zone}.png')
    save(hanging(parts['fringe']), f'fringe-pd-{zone}.png')
    if 'turf' in parts:
        save(Image.fromarray(parts['turf']), f'top-pd-{zone}.png')


if __name__ == '__main__':
    for name in sys.argv[1:] or ZONES:
        build(name)
        print(name, 'done')
