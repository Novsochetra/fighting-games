"""Builds the Dry Baray's own pictures into the game: what stands in its hollows, its decks, trees and
animals, and the four pictures behind its road.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python bc_zone_baray.py [part of a name ...]
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

import bc_zone_baray_decks as decks
import bc_zone_baray_hollows as hollows
import bc_zone_baray_layers as layers
import bc_zone_baray_life as life
import bc_zone_baray_ordered as from_order

ART = Path(__file__).resolve().parents[4] / 'apps/web/games/steel-and-dust-2/assets/backdrops/banteay-chhmar'
FOLDERS = ((hollows, 'dress'), (from_order, 'dress'), (life, 'fx'), (decks, 'decks'))
# the dog is played by the air, so it lies with the animals
MOVED = {'bz-dog': 'fx'}
PARTED = {'bz-outlet', 'bz-culvert', 'bz-conduit', 'bz-store'}


def parted(name, frames):
    """What stays still of a thing and what moves on it, each a picture of its own: the still part is laid with the road,
    behind its edges and what stands before it, and only the moving one is drawn anew each frame."""
    values = np.stack([np.asarray(frame) for frame in frames])
    moving = (values != values[:1]).any(axis=(0, 3))
    base = values[0].copy()
    base[moving & (values[..., 3] == 0).any(axis=0)] = 0
    values[:, ~moving] = 0

    return {name: [Image.fromarray(base)], f'{name}-live': [Image.fromarray(frame) for frame in values]}


def written(folder, name, frames):
    for i, frame in enumerate(frames):
        file = name if len(frames) == 1 else f'{name}-{i}'
        frame.save(ART / folder / f'{file}.png', optimize=True)
        print(folder, file, frame.size, len(frame.getcolors(4096)))


def main(wanted):
    asked = lambda name: not wanted or any(part in name for part in wanted)
    for family, folder in FOLDERS:
        for name, frames in family.pieces().items():
            if not asked(name):
                continue

            for part, pictures in (parted(name, frames) if name in PARTED else {name: frames}).items():
                written(MOVED.get(name, folder), part, pictures)

    for name, paint in layers.LAYERS.items():
        if asked(f'baray-zone-{name}'):
            written('.', f'baray-zone-{name}', [paint()])


if __name__ == '__main__':
    main(sys.argv[1:])
