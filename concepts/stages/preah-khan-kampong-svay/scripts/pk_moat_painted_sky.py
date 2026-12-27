"""The evening over the Lily Moat (`moat/evening`, the zone's plate): the sky of `moat-scene` with its clouds and its half sun, and
what the serpent, the trees and the gate house hide of it: there each row goes on from the open sky at one side to that at the other.

    ~/flux3-env/bin/python pk_moat_painted_sky.py
"""
from functools import cache

import numpy as np

from pk_moat_painted_keep import kept
from pk_moat_painted_scene import ACROSS, CAMERA, CREST, DOWN, HIGH, WIDE, air, bank, scene, serpent
from pk_wall_painted_cut import LUMA
from pk_wall_painted_stones import grown
from pk_wall_painted_tones import calmed

# as wide as the camera's way through the zone asks for, and the painting's first column on it at 0.03 with the plate 84 to the left
PLATE, FIRST = 504, 93
# the sun: its columns and its middle row in the painting. Under the wall's top it goes on as its own upper half turned over: one
# sees it there in the gate's door
SUN, MIDDLE, SUNLIGHT = (264, 324), 101, 150
# the door's light goes down to here, and what is under it is never seen
DOOR_FOOT = 115
# the open sky's tones from the top to the horizon, and how far off them a pixel is cloud or sun
TONES, CLOUD = 40, 14
# how far to each side a pixel is as light as its neighbours, and how much of its own weave is left
LEVEL, WEAVE = 9, 0.3
# so far round a thing its rim is mixed with the sky
EDGE = 2
COLOURS = 80
# a little less orange over the wall than it is painted
CALM = ((0, 1.0), (70, 1.0), (115, 0.93))


def across(row, free):
    """A row whose hidden pixels go over from the free sky at their left to that at their right."""
    there = np.flatnonzero(free)

    return np.stack([np.interp(np.arange(len(row)), there, row[there, channel]) for channel in range(3)], 1)


def open_sky():
    """The painting's sky alone, down to the foot of the gate's door, where only the door shows it."""
    hidden = grown(serpent() | bank(), EDGE)
    hidden[:CREST, slice(*SUN)] = serpent()[:CREST, slice(*SUN)]
    rows = [across(scene()[row], ~hidden[row]) for row in range(CREST)]
    rows += [np.repeat(air()[row][None], WIDE, 0) for row in range(CREST, DOOR_FOOT)]

    return np.array(rows)


def sun(sky):
    """The mask of the half sun with the thin clouds before it."""
    left, past = SUN
    disc = np.zeros(sky.shape[:2], bool)
    disc[:MIDDLE, left:past] = sky[:MIDDLE, left:past] @ LUMA > SUNLIGHT
    for row in np.flatnonzero(disc.any(1)):
        columns = np.flatnonzero(disc[row])
        disc[row, columns[0]:columns[-1] + 1] = True

    return disc


def toned(sky):
    """The open sky in flat tones, whose edges are the painting's own weave; clouds and sun keep their colours."""
    way = air() @ np.array([1.0, 0.6, -0.4])
    height = np.maximum.accumulate(way)
    here = sky @ np.array([1.0, 0.6, -0.4])
    level = np.median(np.stack([np.roll(here, step, 1) for step in range(-LEVEL, LEVEL + 1)]), 0)
    here = level + (here - level) * WEAVE
    steps = np.linspace(height[0], height[-1], TONES + 1)
    index = np.clip(np.searchsorted(steps, here, side='right') - 1, 0, TONES - 1)
    index = calmed(index, rounds=4, least=4)
    middles = (steps[1:] + steps[:-1]) / 2
    colours = np.stack([np.interp(middles, height, air()[:, channel]) for channel in range(3)], 1)
    flat = colours[index]
    own = np.abs(sky - air()[:, None]).max(2) > CLOUD
    own[:CREST] |= sun(sky)[:CREST]

    return np.where(own[..., None], sky, flat), own


@cache
def evening():
    """The plate as it is laid: rows of the screen, columns of its own."""
    sky, own = toned(open_sky())
    disc = sun(sky)
    # its last row is the open sky again, as all that is under it is that row once more
    turned = MIDDLE - 1 - np.arange(DOOR_FOOT - MIDDLE)
    disc[turned[-1]] = False
    sky[MIDDLE:][disc[turned]] = sky[turned][disc[turned]]
    share = np.interp(np.arange(DOOR_FOOT), *zip(*CALM))[:, None, None]
    grey = (sky @ LUMA)[..., None]
    sky = np.where(own[..., None], sky, grey + (sky - grey) * share)

    # past the painting's two ends its own columns turned over
    columns = np.abs(np.arange(-FIRST, PLATE - FIRST))
    columns = np.where(columns >= WIDE, 2 * (WIDE - 1) - columns, columns)
    rows = np.clip(np.arange(HIGH) - DOWN, 0, DOOR_FOOT - 1)

    return np.dstack([sky[rows][:, columns], np.full((HIGH, PLATE), 255.0)])


if __name__ == '__main__':
    assert ACROSS + CAMERA + round(CAMERA * 0.03) == FIRST
    kept('evening', evening(), COLOURS)
