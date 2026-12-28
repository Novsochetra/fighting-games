"""Reads a painting at the size of its own painted pixels, quickly: the median of the nine points at the
middle of each painted pixel. Where the width is known this gives what Pixelize gives, in a second.
"""
import os
from pathlib import Path

import numpy as np
from PIL import Image

from bc_art import MISSION, raw_path
from bc_key import cleared
from bc_fit import folded

# the paintings' own widths, counted from their pixel grids
OWN = {
    'wall-army': 526, 'wall-army-b': 526, 'wall-boats': 281, 'wall-daily': 526,
    'wall-lokesvara': 209, 'wall-lokesvara-b': 200, 'wall-top': 527,
}
# the pictures ordered from ChatGPT: most stand on a grid of 540 across
ASKED = {'great-fig': 357, 'drowned-gate': 312, 'panel-frame': 384}
CACHE = Path(os.environ.get('BC_QUICK', Path.home() / '.cache/banteay-chhmar-quick'))
AROUND = [(down, across) for down in (-1, 0, 1) for across in (-1, 0, 1)]


def sampled(picture, width):
    values = np.asarray(picture)
    height = round(picture.height * width / picture.width)
    rows = ((np.arange(height) + 0.5) * picture.height / height).astype(int)
    columns = ((np.arange(width) + 0.5) * picture.width / width).astype(int)
    points = [values[np.clip(rows + down, 0, picture.height - 1)][:, np.clip(columns + across, 0, picture.width - 1)]
              for down, across in AROUND]

    return np.median(np.stack(points), axis=0).astype(np.uint8)


def source(name):
    asked = MISSION / 'chatgpt' / f'{name}.png'

    return asked if asked.exists() else raw_path(name)


def asked(name, colours=48):
    """One of the lead's pictures, clear round its things."""
    return read(name, ASKED.get(name, 540), True, colours)


def read(name, width=None, keyed=False, colours=48):
    width = width or OWN[name]
    done = CACHE / f'{name}-{width}-{colours}-{"key" if keyed else "whole"}.png'
    if done.exists():
        return Image.open(done).convert('RGBA')

    raw = Image.open(source(name))
    values = sampled(cleared(raw) if keyed else raw.convert('RGBA'), width)
    values[..., 3] = np.where(values[..., 3] > 127, 255, 0)
    values[values[..., 3] == 0] = 0
    CACHE.mkdir(parents=True, exist_ok=True)
    out = folded(Image.fromarray(values, 'RGBA'), colours)
    out.save(done)

    return out
