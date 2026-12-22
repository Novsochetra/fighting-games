"""Two things done to the Ravine's painted gorge (`sp_zone_ravine_gorge.py`): a cleft down the rock where one length of
it meets the next, and its ash-grey scrub warmed.
"""
import numpy as np

CLEFT, LIT_EDGE = np.array([30, 26, 38], float), np.array([206, 112, 66], float)
# the rows the scrub stands on, and what its greys are warmed by
SCRUB_ROWS = (20, 72)
DUN, SAGE = np.array([1.12, 1.0, 0.76]), np.array([0.98, 1.02, 0.86])


def cleft(values, joint, seed):
    """A crack down the rock where one length meets the next: a hair at its lip, wide at its foot, stepping
    aside along the beds it goes through, its right side lit."""
    chance, x = np.random.default_rng(seed), joint
    lean = 1
    for y in range(92, values.shape[0]):
        # a bed holds it straight for a few rows, then it slips along the bed
        x += lean * int(chance.integers(2, 5)) if y % 9 == 4 else int(chance.random() < 0.3) * lean
        lean = -lean if abs(x + lean - joint) > 8 or chance.random() < 0.08 else lean
        x = min(max(x, joint - 9), joint + 9)
        wide = 1 + int(y > 104) + int(y > 122) + int(chance.random() < 0.25)
        # the rock of the side it strays into is carried over to it
        for i in range(min(x, joint), max(x, joint)):
            values[y, i, :3] = values[y, 2 * joint - 1 - i if x > joint else 2 * joint - i, :3]

        values[y, x - wide:x, :3] = CLEFT
        if wide > 1:
            values[y, x, :3] = values[y, x, :3] * 0.6 + LIT_EDGE * 0.4


def warmed(values):
    """the ash grey of the dry scrub, dun where the sun is on it and sage where it is not"""
    red, green, blue = (values[..., i] for i in range(3))
    light = values[..., :3].mean(axis=2)
    ash = (abs(red - blue) < 24) & (abs(red - green) < 18) & (light > 74) & (light < 190)
    ash[:SCRUB_ROWS[0]] = ash[SCRUB_ROWS[1]:] = False
    lit = np.clip((light - 104) / 50, 0, 1)[..., None]
    values[..., :3] = np.where(ash[..., None], values[..., :3] * (DUN * lit + SAGE * (1 - lit)), values[..., :3])
