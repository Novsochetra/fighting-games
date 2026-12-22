"""The way the fall goes down by, out of the cellar under the Fig Ruin's floor: `fall-hole-shaft`, for sp_ride_fall.py."""
import numpy as np
from PIL import Image

import sp_ride_walls as walls
from sp_zone_fig_floor import bond, wall

COURSE = 8
# the last row of the zone's own picture
CELLAR_ENDS = 216


def broken_through(image, insets, seed):
    # a way knocked through brickwork has no straight side: every course of it ends where its own bricks
    # did, `insets` how far in from the first course to the last
    rng = np.random.default_rng(seed)
    values = np.asarray(image).copy()
    courses = image.height // COURSE
    for course, inset in enumerate(np.linspace(*insets, courses)):
        rows = slice(course * COURSE, (course + 1) * COURSE)
        left, right = (max(0, int(inset + rng.integers(-5, 6))) for _ in range(2))
        values[rows, :left] = 0
        values[rows, image.width - right:] = 0
        for edge in (left, image.width - right - 2):
            values[rows, edge:edge + 2, :3] = values[rows, edge:edge + 2, :3] * 0.7

    return Image.fromarray(values, 'RGBA')


def pit(height):
    # the cellar's own wall goes on down behind the hole, and out of its light into the shaft's
    deep = walls.in_shade(bond(CELLAR_ENDS, height), np.linspace(0.5, 0.74, height)[:, None])
    near = wall(CELLAR_ENDS, height)[..., :3]
    share = np.clip(np.arange(height) / 44, 0, 1)[:, None, None]

    return walls.opaque(near * (1 - share) + deep * share)


def fall_hole_shaft():
    # as tall as the engine lays it, so it is laid once: narrower course by course, till the way is lost
    # in the shaft's own dark
    return broken_through(pit(80), (12, 44), 5)
