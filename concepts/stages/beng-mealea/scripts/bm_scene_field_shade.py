"""Shade in the Rubble Field: under the raiders' decks and the leaves' on a pile of planks, and the low mist between the
giants and the thicket."""
import numpy as np
from PIL import Image
from scipy.ndimage import uniform_filter1d

from bm_art import BACKDROPS
from bm_inks import SHADE
from bm_kit_matter import noise


def shaded(depth):
    out = np.zeros((*depth.shape, 4), np.uint8)
    out[..., :3] = SHADE['field']
    out[..., 3] = depth

    return Image.fromarray(out)


def field(width, tall, lattice, seed):
    return noise((max(width, 16), max(tall, 16)), lattice, seed)[:tall, :width]


# each deck's shade by its width: how tall it is, its seed (what falls through it: bm_scene_field_slits.py), its floor's
# row from each column on: the shade stops there, or the floor's own lip would lie in it
DECKS = {
    'loading': (60, 58, 5, ((0, 51), (30, 58))), 'boards': (108, 50, 6, ((0, 51), (14, 43), (46, 51))), 'court': (156, 51, 8, ((0, 50),)),
}
# how far over the floor the wall behind it is dark again, so that a lit floor stands off it
FOOT = 11


def under_deck(name):
    """Deepest under the boards and close over the floor. Flat depths, their edges uneven."""
    width, tall, seed, steps = DECKS[name]
    y, x = np.mgrid[0:tall, 0:width]
    uneven = field(width, tall, (26, 9), seed) * 4
    froms, rows = zip(*steps)
    floor = np.asarray(rows)[np.searchsorted(froms, x, side='right') - 1]
    # over a step of the floor its edge slopes, for the wall knows of none
    over = uniform_filter1d(floor.astype(float), 13, axis=1) - FOOT + uneven
    depth = np.select([y < 7 + uneven * 0.6, y < 24 + uneven, y > over], [150, 120, 122], 88)
    depth = np.where((x < 2) | (x > width - 3) | (y >= floor), 0, depth)

    return shaded(depth)


def leaf_shade():
    """The leaves' shade on the raiders' pile of planks and on nothing round it, holes of day in it."""
    pile = np.asarray(Image.open(BACKDROPS / 'dress/hide-planks.png').convert('RGBA'))[..., 3] > 250
    tall, width = pile.shape
    holes = field(width, tall, (9, 6), 4) + 0.55 * field(width, tall, (4, 3), 9)
    depth = np.select([holes > 0.4, holes > 0.2], [18, 62], 104)

    return shaded(np.where(pile, depth, 0))


MIST, PALE, WARM = (720, 48), (214, 224, 176), (240, 232, 184)
# (its middle, its row, half its length, half its height)
BANKS = ((60, 28, 92, 6), (190, 36, 70, 4), (322, 24, 100, 7), (452, 34, 76, 4), (560, 26, 88, 6), (672, 35, 66, 4))


def mist():
    """Long low banks that thin out in dashes, wide enough to drift round for ever."""
    width, tall = MIST
    y, x = np.mgrid[0:tall, 0:width]
    grain = noise(MIST, (26, 1.8), 3) * 0.5 + noise(MIST, (70, 6), 4) * 0.35
    out = np.zeros((tall, width, 4), np.uint8)
    for middle, row, half, high in BANKS:
        across = np.abs((x - middle + width / 2) % width - width / 2) / half
        far = np.hypot(across, (y - row) / high)
        for reach, alpha in ((1.0, 70), (0.72, 112), (0.46, 156)):
            on = far + grain * 0.55 < reach
            out[on, :3] = WARM if alpha == 156 else PALE
            out[on, 3] = np.maximum(out[on, 3], alpha)

    return Image.fromarray(out)


SHADES = {
    **{f'field-shade-{name}': lambda name=name: under_deck(name) for name in DECKS},
    'field-shade-leaves': leaf_shade,
}
