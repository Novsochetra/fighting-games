"""The first water of the Lily Moat, with what stands on the far bank upside down in it (the lower half of `moat/far-bank`): the
light on the water of `moat-scene`, every stroke of it whole, on the tones of our own water."""
import numpy as np

from pk_moat_painted_scene import DOWN, SHORE, scene, serpent, still
from pk_moat_painted_tones import water_at
from pk_wall_painted_cut import LUMA

# the rows of it in the painting
WATER = (SHORE, 158)
# the painted columns that neither the serpent nor the sun's path is before, down to where the bridge begins
OPEN, BRIDGE, BRIDGE_ENDS = ((0, 61), (62, 88), (322, 384)), 150, 252
# where the painting shows the light of a guardian, its middle: under one that has none in the painting lies one of these, with the
# strokes whose own middle is no farther from it
MIRRORED, NEAR, LONGEST = (259, 328, 375), 9, 26
# the row of pillars once more, to the left of the painting
AGAIN, PILLARS = (-59, -118), (0, 59)
# a pixel so much lighter than the plain water of its row is a stroke
STROKE = 5
# the painting's dashes of a colder shade are no darker here than so much under the plain water
SHADE = 6
# the line of light where wall and water meet is a breath only
GLOW, STRONG = 0.4, 0.92


def runs(mask):
    """First and past of every unbroken run in a row."""
    ends = np.flatnonzero(np.diff(np.pad(mask.astype(int), 1)))

    return list(zip(ends[::2], ends[1::2]))


def off():
    """How far the painted water is from its own still tone, and the same for what is plain between two strokes."""
    first, past = WATER
    all_of_it = scene()[first:past] - still()[:past - first, None]
    all_of_it[serpent()[first:past]] = 0
    columns = np.concatenate([np.arange(*ends) for ends in OPEN[1:]])
    order = np.argsort(all_of_it[:, columns] @ LUMA, 1)[:, len(columns) * 2 // 5]
    plain = np.pad(all_of_it[np.arange(past - first), columns[order]], ((3, 3), (0, 0)), 'edge')

    return all_of_it, np.median(np.stack([plain[step:len(plain) - 6 + step] for step in range(7)]), 0)


def shown(wide, start, guardians):
    """`start`: the column of the layer that the painting's first comes to; `guardians`: the middles of all of them there."""
    light, plain = off()
    on = np.repeat(plain[:, None], wide, 1)
    lit = (light - plain[:, None]) @ LUMA > STROKE
    for number, middle in enumerate(guardians):
        source = MIRRORED[number % len(MIRRORED)]
        for row, found in enumerate(runs(line) for line in lit):
            for first, past in found:
                if abs((first + past) / 2 - source) < NEAR and past - first < LONGEST:
                    at = first + middle - source
                    on[row, max(at, 0):at + past - first] = light[row, first + max(-at, 0):past][:max(wide - max(at, 0), 0)]

    above = BRIDGE - SHORE
    for first, past in OPEN:
        on[:above, start + first:start + past] = light[:above, first:past]
    for first, past in OPEN[1:]:
        own = np.quantile(light[:, first:past], 0.4, axis=1)[:, None]
        below = above if first < BRIDGE_ENDS else len(on)
        on[:below, start + first:start + past] = (light[:, first:past] - own + plain[:, None])[:below]
    for step in AGAIN:
        at = start + step
        on[:above, max(at, 0):at + PILLARS[1]] = light[:above, max(-at, 0):PILLARS[1]]
    on = np.maximum(on, np.minimum(plain[:, None], 0) - SHADE)
    on[0] *= GLOW

    base = water_at(np.arange(*WATER) + DOWN)[:, None]
    away = np.interp(np.arange(*WATER), (WATER[1] - 8, WATER[1]), (1, 0.35))[:, None, None]

    return np.dstack([np.clip(base + on * STRONG * away, 0, 255), np.full((len(on), wide), 255.0)])
