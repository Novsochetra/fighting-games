"""The egrets on a plane behind the road and far off, drawn small by the painter (`rework/ed-egrets-small`).
np_air_birds.py saves them."""
from functools import lru_cache

import numpy as np
from PIL import Image

import np_cells
from np_art import MISSION

SHEET = MISSION / 'chatgpt/rework/ed-egrets-small.png'
# plumage, its two shades, bill and legs; how much each weighs, the backdrop first; a crumb is smaller
TONES, LEGS = ((254, 244, 220), (204, 210, 194), (152, 166, 164), (84, 80, 92)), 4
WEIGHTS, LARGE = (1, 1, 1, 1.05, 1.7), 1500
# the painter's legs and bills came a little plum: they are the slate he was asked for
PAINTED = np.array((*TONES[:3], (74, 84, 82)))

# the birds of the sheet by name, row after row (its second row is the first one smaller), and what each beat of
# the wings and each rest of a visitor shows
NAMES = ('up', 'level', 'down', 'rising', 'glide', *(None,) * 5, 'landing', 'upright', 'drawn-in', 'fishing')
BEAT = ('up', 'up', 'level', 'level', 'down', 'down', 'rising', 'rising')
RESTS = {'stand-0': 'upright', 'stand-1': 'drawn-in', 'stand-2': 'fishing', 'stand-3': 'drawn-in'}
WINGS = {'glide': 'glide', 'bank': 'level', 'land-0': 'rising', 'land-1': 'landing'}


@lru_cache(maxsize=None)
def birds(cell):
    drawn = np_cells.things(np_cells.toned(SHEET, TONES), LARGE, rows=3)

    return {name: np_cells.reduced(one, cell, WEIGHTS) for name, one in zip(NAMES, drawn) if name}


def held(pixels, numbers, size, head):
    """On the wing it is held by its bill, so the wings beat and the bird stays."""
    rows, columns = np.nonzero(numbers == LEGS)
    front = (columns > numbers.shape[1] * 0.62) & (rows < numbers.shape[0] * 0.62)
    out = Image.new('RGBA', (size, size))
    out.paste(Image.fromarray(pixels), (head[0] - int(columns[front].min()), head[1] - int(rows[front].min())))

    return out


def on_feet(pixels, size):
    out = Image.new('RGBA', (size, size))
    out.paste(Image.fromarray(pixels), ((size - pixels.shape[1]) // 2, size - pixels.shape[0]))

    return out


def small(name, cell, size, head, haze):
    """Every pose of a bird under its name in `fx/`, on a square canvas of `size` px, all its tones as deep in the
    haze as it is far."""
    tint, share = haze
    drawn = birds(cell)
    looks = {pose: np_cells.painted(one, PAINTED * (1 - share) + np.array(tint) * share) for pose, one in drawn.items()}
    wings = {**{str(i): pose for i, pose in enumerate(BEAT)}, **WINGS}
    out = {pose: held(looks[shown], drawn[shown], size, head) for pose, shown in wings.items()}
    out.update({pose: on_feet(looks[shown], size) for pose, shown in RESTS.items()})

    return {f'fx/{name}-{pose}': picture for pose, picture in out.items()}
