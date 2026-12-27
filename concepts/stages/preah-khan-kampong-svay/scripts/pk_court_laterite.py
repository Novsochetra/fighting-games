"""The Garuda Court's laterite, painted stone by stone: one red-brown rock in a few near tones. A stone's face is broad
patches of light, brighter to its upper edge and to the sun on its right; most stones are bare, and those that are worn
are worn each in one way (`pk_court_worn.py`).
"""
import numpy as np

from pk_court_inks import inks
from pk_court_worn import BODY, DEEP, LIGHT, RIM, SHADE, WEAR, split, turned_away
from pk_shared_lib import near
from pk_sheet import clear

# the size of a patch of light, and where a face goes from one tone to the next
PATCH, TURNS = (7, 13), (0.3, 0.47, 0.63)
# how many pixels in from its border a block is round
WORN_ROUND = 3


def clouds(shape, cell, rng):
    """Chance that changes slowly: a coarse grid, and the way between its points."""
    tall, wide = shape
    rows, columns = np.arange(tall) / cell[0], np.arange(wide) / cell[1]
    grid = rng.random((int(rows[-1]) + 2, int(columns[-1]) + 2))
    top, left = rows.astype(int), columns.astype(int)
    down, across = (rows - top)[:, None], (columns - left)[None]
    upper = grid[top][:, left] * (1 - across) + grid[top][:, left + 1] * across
    lower = grid[top + 1][:, left] * (1 - across) + grid[top + 1][:, left + 1] * across

    return upper * (1 - down) + lower * down


def settled(tones):
    """No tone lies in a single pixel: one that has no neighbour of its own takes the one beside it."""
    out = tones.copy()
    for tone in range(LIGHT, SHADE + 1):
        mask = tones == tone
        alone = mask & ~near(mask)
        out[alone] = np.roll(tones, 1, 1)[alone]

    return out


def within(shape, step):
    """How many of its own pixels lie between each pixel of a shape and its border, one way: (rows, columns) of a step."""
    padded = np.pad(shape, 1)
    count, still = np.zeros(padded.shape, int), padded.copy()
    for _ in range(max(shape.shape)):
        still = still & np.roll(still, step, (0, 1)) & padded
        count += still

    return count[1:-1, 1:-1]


def lit(shape, rng):
    """The tones of a worn block of any shape: brighter to its upper edge and its sunny side, darker to its foot."""
    tall, wide = shape.shape
    up, down, far, sunny = (within(shape, step) for step in ((1, 0), (-1, 0), (0, 1), (0, -1)))
    edge = lambda way, start=0: np.clip(1 - (way - start) / WORN_ROUND, 0, 1)
    y, x = np.mgrid[:tall, :wide]
    level = 0.5 + (clouds((tall, wide), PATCH, rng) - 0.5) * 0.5
    level += 0.2 * edge(up, 1) - 0.28 * edge(down, 1) + 0.16 * edge(sunny) - 0.2 * edge(far)
    level += 0.12 * (x / wide - 0.5) - 0.14 * (y / tall - 0.5)
    # the border between two tones is worn, not ruled
    level += (clouds((tall, wide), (1.3, 1.7), rng) - 0.5) * 0.16
    out = settled(BODY + 1 - np.digitize(level, TURNS))
    out[(down == 0) | (far == 0)] = SHADE
    out[(sunny == 0) & (y < tall * 0.6)] = LIGHT
    # the sun lies along the upper edge in a few long strokes
    strokes = clouds((1, wide), (1, 5), rng)[0] > 0.4
    out[up == 0] = np.where(np.broadcast_to(strokes, shape.shape)[up == 0], RIM, LIGHT)
    deep = clouds((1, wide), (1, 6), rng)[0] > 0.6
    out[(down == 0) & (up > 0) & deep] = DEEP
    out[~shape] = -1

    return out


def painted(tones, ramp):
    out = clear(*tones.shape)
    kept = tones >= 0
    out[kept, :3] = inks(ramp)[tones[kept]]
    out[kept, 3] = 255

    return out


def stone(wide, tall, ramp='day', wear='', seed=1, path=()):
    """One squared stone, its corners round, nothing round it. `wear`: names of `WEAR`, or none; `path`: a crack drawn
    for it, its column on each row; what is left of that has sunk a little out of the sun."""
    rng = np.random.default_rng(seed)
    tones = split(turned_away(lit(np.ones((tall, wide), bool), rng), path), path)
    for one in wear.split():
        tones = WEAR[one](tones, rng)
    for y, x in ((0, 0), (0, -1), (-1, 0), (-1, -1)):
        tones[y, x] = -1

    return painted(tones, ramp)
