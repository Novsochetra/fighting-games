"""The Garuda Court's paving, painted slab by slab with the hand of its laterite (`pk_court_laterite.py`) in a paler stone:
an upper edge the sun lies along, a flat face in a few broad patches, a soft under edge, and one clean joint between two
slabs. Most are bare; a few have one thing the years did to them.
"""
import numpy as np

from pk_court_laterite import clouds, settled
from pk_court_worn import BODY, DEEP, HIGH, LIGHT, LOW, RIM, SHADE

# how tall a slab is, over the joint it lies on
TALL = 7


def chipped(tones, rng, hand):
    """An upper corner knocked off: a rough hollow with a lit lip under it, so nobody's foot stands on air."""
    wide = tones.shape[1]
    out = tones if hand == 'l' else tones[:, ::-1]
    for row, reach in enumerate((rng.integers(5, 8), rng.integers(4, 6), rng.integers(2, 4))):
        reach = min(int(reach), wide - 2)
        out[row, :reach] = SHADE if row == 0 else LOW
        out[row, reach:reach + 1] = LIGHT
        out[row + 1, max(0, reach - 2):reach + 1] = LIGHT

    return tones


def cracked(tones, rng):
    """From the walk line down on a slant, in short steps, its lip on the right lit."""
    x = int(tones.shape[1] * rng.uniform(0.35, 0.6))
    way = int(rng.choice((-1, 1)))
    for row in range(TALL):
        tones[row, x] = DEEP
        if row and x + 1 < tones.shape[1]:
            tones[row, x + 1] = LIGHT if row < 4 else HIGH
        x = int(np.clip(x + way * rng.choice((0, 1, 1, 2)), 2, tones.shape[1] - 3))

    return tones


def flaked(tones, rng):
    """A thin scale gone from the under edge, higher in its middle; its upper edge throws a shade."""
    wide = tones.shape[1]
    reach = int(min(wide * 0.5, rng.integers(9, 15)))
    first = int(rng.uniform(0.15, 0.4) * wide)
    for i in range(reach):
        high = 2 if 2 < i < reach - 3 else 1
        tones[TALL - 1 - high, first + i] = SHADE
        tones[TALL - high:, first + i] = HIGH if i > reach * 0.6 else BODY

    return tones


def trodden(tones, rng):
    """Worn dull along its middle, where everybody walks."""
    wide = tones.shape[1]
    first, last = int(wide * rng.uniform(0.15, 0.3)), int(wide * rng.uniform(0.65, 0.85))
    tones[0, first:last] = LIGHT
    tones[1, first + 2:last - 3] = HIGH

    return tones


WEAR = {
    'chip-l': lambda tones, rng: chipped(tones, rng, 'l'), 'chip-r': lambda tones, rng: chipped(tones, rng, 'r'),
    'crack': cracked, 'flake': flaked, 'trodden': trodden,
}


def in_the_sun(tones, rng):
    """The end of a step: the light of its upper edge turns the corner and runs down it, uneven, and fades."""
    down = int(rng.integers(3, 6))
    tones[0:2, -2:] = RIM
    tones[1:down, -1] = RIM
    tones[down:down + 1, -1] = LIGHT
    tones[2:max(3, down - 1), -2] = LIGHT
    tones[down + 1:, -1] = HIGH

    return tones


def slab(wide, wear='', seed=1, is_end=False):
    """The number of the tone on every pixel of one."""
    rng = np.random.default_rng(seed)
    face = clouds((TALL, wide), (5, 15), rng) + 0.1 * (0.5 - np.arange(TALL)[:, None] / TALL)
    # the border between two tones is worn, not ruled
    face += (clouds((TALL, wide), (1.3, 1.9), rng) - 0.5) * 0.2
    tones = settled(np.select([face > 0.68, face < 0.3], [HIGH, LOW], BODY))
    tones[0] = np.where(clouds((1, wide), (1, 9), rng)[0] > 0.3, RIM, LIGHT)
    tones[1] = np.where(clouds((1, wide), (1, 8), rng)[0] > 0.42, LIGHT, HIGH)
    tones[-1] = np.where(clouds((1, wide), (1, 7), rng)[0] > 0.45, LOW, SHADE)
    tones[1:, 0] = np.minimum(tones[1:, 0] + 1, SHADE)
    for one in wear.split():
        tones = WEAR[one](tones, rng)
    if is_end:
        tones = in_the_sun(tones, rng)

    return tones
