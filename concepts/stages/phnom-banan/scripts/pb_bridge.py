"""Puts the Sangker bridge's wood and the Riverbank's toll bar into the game: painted old bamboo, set together at the
painting's size, each zone's pieces through the user's Pixelize in one run (pb_bamboo_sheet.py). The three planes are
colour moves after that, one colour to one. Run after pb_true_pixels.py and pb_bridge_calm.py.

    ~/flux3-env/bin/python -B pb_bridge.py
"""
import sys

import numpy as np

from pb_art import BACKDROPS, save
from pb_bamboo import solid_of
from pb_bamboo_sheet import through_pixelize
from pb_bridge_kit import pictures
from pb_bridge_span import span, tolls
from pb_bridge_works import works
from pb_true_pixels import lone_share, swatch

SPRITES = BACKDROPS.parents[1] / 'sprites/lake'
# what Pixelize gives the wood of each zone; the planes make more of them
INKS, SHORE_INKS = 12, 8


def told(name, picture):
    values = np.asarray(picture).astype(int)
    solid = values[..., 3] > 0
    colours = len(np.unique(values[solid][:, :3], axis=0))
    print(f'{name}: {picture.size}, {colours} colours, {lone_share(values):.1%} alone, alpha {np.unique(values[..., 3])}')


def bridge():
    return {**pictures(), **works(), 'span': span()}


def shore():
    return {f'dress/rb-toll-{i}': picture for i, picture in enumerate(tolls())}


def build():
    done = through_pixelize('bamboo-bridge', INKS, bridge)
    swatch(np.unique(np.concatenate([solid_of(picture) for picture in done.values()]), axis=0), 'bamboo-bridge')
    if 'toll' in sys.argv:
        done |= through_pixelize('bamboo-toll', SHORE_INKS, shore)
    for name, picture in done.items():
        told(name, picture)
        save(picture, SPRITES / 'pb-span.png' if name == 'span' else f'{name}.png')


if __name__ == '__main__':
    build()
