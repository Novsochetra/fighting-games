"""The Ap's colours: one ramp of blue-green for her hair, bluer than the stones of her court and open enough
that its middle is lighter than they are, one of pale jade for her face, what is left of both with her light
gone, the thorns that hold her, and what she goes home in: hair of a calm green-grey, and the gold of a lamp,
down to the bead she ends as.

A picture of her is a grid of these inks by number; 0 is clear.
"""
import numpy as np

from bm_kit_matter import ramp

HAIR = ramp('#07202b', '#113c50', '#265d79', '#397896', '#5294ac', '#7cbac4', '#aaded9', '#d6f0ea')
FACE = ramp('#43707b', '#6a9da3', '#97c1c0', '#bcd9d4', '#d8eae5', '#ecf6f1')
DIM = ramp('#2d5261', '#426b77', '#5a858f')
CANE = ramp('#33291f', '#6b5433', '#a68a50', '#dccb92')
GOLD = ramp('#8a6636', '#c79a54', '#e8c37e', '#f6dea6', '#fcedc6', '#fff9e2')
WARM = ramp('#1b2a28', '#2f463d', '#456052', '#5f7c68')
# her lids and her mouth as she grows small, as in the dark of a line her face would be a mask with two slits, and what
# lies between the green of her hair and the gold as it runs in
SOFT = ramp('#a86f3c', '#7a6a3a')

RAMPS = (HAIR, FACE, DIM, CANE, GOLD, WARM, SOFT)
COLOURS = np.concatenate([[(0, 0, 0)], *RAMPS]).round().astype(np.uint8)
CLEAR = 0


def _numbers():
    start, found = 1, []
    for colours in RAMPS:
        found.append(tuple(range(start, start + len(colours))))
        start += len(colours)

    return found


HAIR_INKS, FACE_INKS, DIM_INKS, CANE_INKS, GOLD_INKS, WARM_INKS, SOFT_INKS = _numbers()
LINE = HAIR_INKS[0]

LIGHT = np.array([0.3, 0.59, 0.11])


def rgba(grid):
    """A grid of inks as pixels."""
    return np.dstack([COLOURS[grid], np.where(grid == CLEAR, 0, 255).astype(np.uint8)])
