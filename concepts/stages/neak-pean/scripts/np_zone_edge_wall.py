"""The dyke of Baray's Edge as one picture as wide as the zone, laid together from the paintings: the
wall's stretches side by side in the world's columns, cut to the ground's steps, the arches, the bank and
the pools set in it, whole stones along every step."""
import numpy as np

import np_zone_edge_stone as stones

WIDE, TALL = 1536, 272
# the zone's left wall lies this far along the road
LEFT = 300
# the painted wall's first row, so its algae begins just over the lake's line (row 196)
FIRST = 124
# (offset it begins at, stretch, the painting's column there, rows it lies higher): each begins behind something
# that covers the join, and the algae climbs under the washed-out bank and the basins
SPANS = [(-300, 'courses', 0, 0), (212, 'broken', 0, 0), (462, 'slumped', 286, 13), (580, 'courses', 236, 13),
         (856, 'courses', 24, 0)]

# the ground of the zone, (offset, rise)
GROUND = [(-300, 0), (20, 8), (36, 16), (52, 24), (68, 32), (84, 40), (100, 48), (292, 56), (372, 16), (388, 0), (452, 16),
          (468, 32), (484, 48), (500, 64), (692, 24), (724, 16), (836, 24), (852, 32),
          (980, 24), (996, 16), (1012, 8), (1028, None)]


def at_world(offset):
    return LEFT + offset


def surface():
    """The row of the ground in every column of the road; under the screen where the wall has ended."""
    rows = np.zeros(WIDE, int)
    for offset, rise in GROUND:
        rows[at_world(offset):] = TALL if rise is None else 184 - rise

    return rows


def wall():
    """The painted wall under the whole road, solid, as the tile kit's fill needs it."""
    out = np.zeros((TALL, WIDE, 4), np.uint8)
    for (offset, name, start, up), follows in zip(SPANS, [*SPANS[1:], (WIDE - LEFT,)]):
        painted = stones.stretch(name)
        columns = np.arange(at_world(offset), at_world(follows[0]))
        first = FIRST - up
        rows = (np.arange(TALL) - first) % len(painted)
        # under its foot the wall goes on in its own lower courses
        rows[first + len(painted):] = len(painted) - 24 + rows[first + len(painted):] % 24
        out[:, columns] = painted[rows][:, (columns - at_world(offset) + start) % painted.shape[1]]

    dark = out[..., 3] == 0
    out[dark] = (*out[~dark][:, :3].min(0), 255)
    out[..., 3] = 255

    return out


def opening(solid):
    """What a picture holds open: air it closes in on every side but its foot, larger than a crack. Its last
    rows are too ragged to tell, and go with the row over them."""
    air = stones.joined(~solid[:-4])
    outside = set(air[0]) | set(air[:, 0]) | set(air[:, -1])
    sizes = np.bincount(air.ravel())
    held = np.isin(air, [spot for spot in range(1, len(sizes)) if spot not in outside and sizes[spot] > 60])

    return np.vstack([held, np.repeat(held[-1:], 4, 0)])


def lay(canvas, piece, offset, row, pierces=False):
    """Sets a picture in the wall; with `pierces` its openings go through the wall and on down under its foot."""
    pixels = np.asarray(piece)
    x = at_world(offset)
    part = canvas[row:row + pixels.shape[0], x:x + pixels.shape[1]]
    pixels = pixels[:part.shape[0], :part.shape[1]]
    solid = pixels[..., 3] > 0
    if pierces:
        open_air = opening(solid)
        part[open_air] = 0
        canvas[row + pixels.shape[0]:, x:x + pixels.shape[1]][:, open_air[-1]] = 0

    part[solid] = pixels[solid]
