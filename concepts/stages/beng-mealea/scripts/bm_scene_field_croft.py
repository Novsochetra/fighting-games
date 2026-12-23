"""The undercroft of the library: the wall it stands on, stone by stone in its own shade, and what one sees through one
of its two mouths."""
import numpy as np

from bm_scene_field_ferns import fern
from bm_scene_field_heaps import heap, mossy, shown
from bm_scene_field_tones import HEAP_STONE, NEAR_LEAF

# the wall behind the terrace's rubble: its upper left corner in the zone, its size
WALL_AT, WALL = (734, 162), (148, 46)


def wall():
    """Behind the chinks of the rubble, or the day would stand in them: the deeper the darker, no stone of it pale."""
    width, tall = WALL
    y, x = np.mgrid[0:tall, 0:width]
    course = y // 9
    along = x + 8 * (course % 2) + 3 * (course % 3)
    joint = (y % 9 == 0) | (along % 17 == 0)
    lit = (y % 9 == 1) | (along % 17 == 1)
    own = ((course * 7 + along // 17 * 5) % 4) * 0.035

    return shown(np.where(joint, 0.02, np.where(lit, 0.34, 0.16 + own)), HEAP_STONE)


MOUTH = (48, 36)
# how light a round pillar is across, from the side of the day
ROUND = (0.72, 0.62, 0.52, 0.46, 0.4, 0.3, 0.2, 0.06)


def vaulted(width, tall):
    """The vault from its own floor: its far wall in the shade, and from both sides its corbels, course over course, each
    with a thread of light along its foot."""
    y, x = np.mgrid[0:tall, 0:width]
    course = y // 7
    along = x + 7 * (course % 2)
    joint = (y % 7 == 0) | (along % 17 == 0)
    stones = np.where(joint, 0.1, np.where(y % 7 == 1, 0.36, 0.27 + 0.04 * ((course * 5 + along // 17) % 3)))
    for row, reach in ((0, 19), (4, 13), (8, 7)):
        near = np.minimum(x, width - 1 - x) < reach - (x > width / 2) * 2
        stones[(y >= row) & (y < row + 4) & near] = 0.12
        stones[(y == row + 3) & near] = 0.3

    return stones


def undercroft():
    """One mouth of the vault under the library: two pillars of it, and through a hole in its crown the noon comes down on
    what fell out of there, a heap with a fern on it that stands just out of the water."""
    width, tall = MOUTH
    y, x = np.mgrid[0:tall, 0:width]
    stones = vaulted(width, tall)
    beam = np.abs(x - (17 + y * 0.3)) / (3.6 + y * 0.09)
    stones = np.where(beam < 0.55, stones * 0.4 + 0.58, np.where(beam < 1, stones * 0.6 + 0.3, stones))
    stones[0:2, 13:21] = 0.9
    for left, share in ((4, 1), (36, 0.8)):
        for column, tone in enumerate(ROUND):
            stones[7:, left + column] = tone * share

        for row, out in ((5, 2), (6, 1), (32, 1), (33, 1), (34, 2), (35, 2)):
            stones[row, left - out:left + 8 + out] = 0.66 * share if row in (5, 32, 34) else 0.34 * share

        stones[21, left:left + 8] = 0.08
        stones[22, left:left + 3] = 0.7 * share

    out = shown(np.clip(stones, 0, 1), HEAP_STONE)
    fallen = heap(width, tall, [(0, 60), (16, 38), (20, 32), (25, 29), (31, 31), (34, 38), (47, 60)], 14)
    out.alpha_composite(shown(np.clip(fallen * np.where(beam < 1.1, 1.25, 0.66), 0, 1), HEAP_STONE))
    green = mossy(fallen, 5, 0.8, 2)
    fern(green, 27, 31, 10, 8, 0.8)
    out.alpha_composite(shown(green, NEAR_LEAF))

    return out


CROFT = {'field-croft-wall': wall, 'field-croft-day': undercroft}
