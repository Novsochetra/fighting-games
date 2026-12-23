"""What lies on the gallery's floor and hangs over its edge, so that no stretch of it looks like the
last: fallen blocks, a loose slab, moss that came over the lip, rain in a hollow of the stone. For the
zone's builder to set by hand; a piece in `SINK` goes that many rows down over the slabs' own face.

    ~/flux3-env/bin/python bm_kit_pass_dress.py    # into the game, dress/pass-kit-<name>.png
"""
import numpy as np
from PIL import Image

from bm_art import save
from bm_kit_matter import calmed, paint
from bm_kit_pass_faces import AIR, tones_of
from bm_kit_pass_inks import DAMP, MOSS, SLATE, WARM, WET
from bm_kit_pass_wear import locks_of

FACE = dict(base=3.6, own=0.1, damp=0, patch=0.8, light=2.4, low=0.8, joint=0.4, tight=0, kinds=(0.2, 0.2, 0.3, 0.3, 0, 0))
# as (how wide, how far its locks hang)
MOSSES = {'moss-0': (15, 5), 'moss-1': (26, 9), 'moss-2': (38, 7)}
SINK = {'moss-0': 6, 'moss-1': 10, 'moss-2': 8, 'puddle': 3}


def block(wide, tall, seed):
    """A block of the wall on its own, both its upper corners knocked off."""
    random = np.random.default_rng(seed)
    labels = np.zeros((tall, wide), int)
    for hand in (slice(None), slice(None, None, -1)):
        deep, long = random.integers(1, 4), random.integers(2, 7)
        for row in range(deep):
            labels[row, hand][:round(long * (1 - row / deep))] = AIR

    return calmed(tones_of(labels, FACE, seed, wrap=False))


def hung_moss(wide, hangs, seed):
    """Moss over the lip of a slab: a cushion all along it, thin at its ends, and locks down its face."""
    random = np.random.default_rng(seed)
    long = np.full(wide, 1)
    for first, reach, lock in locks_of(wide, hangs, random):
        for i in range(min(reach, wide - first)):
            long[first + i] = max(1, lock - (i in (0, reach - 1)) * int(random.integers(1, 3)))

    out = np.full((hangs + 3, wide), np.nan)
    for x in range(wide):
        inward = min(x, wide - 1 - x)
        top = 2 - int(inward > 1) - int(inward > 3 and random.random() < 0.45)
        rows = np.arange(top, min(hangs + 2, 2 + int(long[x] * min(1, (inward + 1) / 3))) + 1)
        out[rows, x] = np.interp(rows, (top, top + 1.6, rows[-1] + 1), (4.0, 2.8, 1.0))

    return out


def puddle(wide=30):
    out = np.full((3, wide), np.nan)
    out[0], out[1, 1:-1], out[2, 4:-5] = 2, 2, 1
    for left, long in ((3, 6), (14, 4), (21, 7)):
        out[0, left:left + long] = 4
        out[0, left + long // 2] = 5
        out[1, left + 1:left + long - 1] = 3

    return out


def pictures():
    made = {name: paint(hung_moss(*spec, 30 + spec[0]), MOSS) for name, spec in MOSSES.items()}
    made |= {
        'block-0': paint(block(22, 14, 6), SLATE), 'block-1': paint(block(14, 10, 12), DAMP), 'block-2': paint(block(17, 9, 21), WARM),
        'slab': paint(block(27, 7, 9) + 0.8, SLATE), 'puddle': paint(puddle(), WET),
    }

    return {name: Image.fromarray(picture) for name, picture in made.items()}


if __name__ == '__main__':
    for piece, picture in pictures().items():
        print(save(picture, f'backdrops/beng-mealea/dress/pass-kit-{piece}.png', 24))
