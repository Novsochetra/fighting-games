"""The stone kits of Banteay Chhmar’s open zones, drawn stone by stone in the colours and the manner of
their paintings: `kit-` (the atlas), `mat-` (long runs of tops and edges), `fill-` (the wall, laid in the
world's own rows), `fringe-` (what hangs under every underside) and `ends-` (its open ends). The same pictures every run.

    ~/flux3-env/bin/python bc_kits.py [baray bed cause sanct]
"""
import importlib
import sys

import numpy as np
from PIL import Image

from bc_art import save
from bc_kit_ends import cropped, ends
from bc_kit_sheet import atlas, mat

ZONES = ('baray', 'bed', 'cause', 'sanct')


def in_ramps(picture, module):
    """The solid pixels on the kit's own ramps again, where a soft shade was laid over one."""
    pixels = np.asarray(picture).copy()
    ramps = [value for value in vars(module).values() if isinstance(value, np.ndarray) and value.shape[1:] == (3,)]
    colours = np.unique(np.concatenate(ramps), axis=0)
    solid = pixels[..., 3] == 255
    away = np.abs(pixels[solid][:, None, :3] - colours[None]).sum(-1)
    pixels[solid, :3] = colours[away.argmin(1)]
    pixels[pixels[..., 3] == 0] = 0

    return Image.fromarray(pixels)


def build(zone):
    module = importlib.import_module(f'bc_kit_{zone}')
    parts = module.kit()
    save(in_ramps(atlas(parts), module), f'kit-bc-{zone}.png')
    save(in_ramps(mat(parts), module), f'mat-bc-{zone}.png')
    save(Image.fromarray(parts['fill']), f'fill-bc-{zone}.png')
    strip, layers = cropped(parts['fringe'])
    save(Image.fromarray(strip), f'fringe-bc-{zone}.png')
    save(Image.fromarray(ends(layers, parts['shade'], parts.get('spandrel', strip))), f'ends-bc-{zone}.png')


if __name__ == '__main__':
    for name in sys.argv[1:] or ZONES:
        build(name)
        print(name, 'done')
