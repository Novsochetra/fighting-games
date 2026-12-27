"""The two low halls of the Fallen Galleries out of ChatGPT's paintings: their back walls (`low-wall-west`, `low-wall-east`), the
window in the left one (`low-window`), the four pillars (`pillar-...`) and the oil lamp (`oil-bracket-0` to `-2`).

    ~/flux3-env/bin/python pk_hall_painted_halls.py

Columns and rows are those of the screen with the camera at offset 283 of the zone.
"""
import numpy as np

from pk_hall_painted_bays import BENT, EAST, EAST_AT, east_bay, flame, lamplit, west_bay
from pk_hall_painted_keep import CAMERA, SCREEN, kept
from pk_hall_painted_lights import window
from pk_hall_painted_pillars import pillar
from pk_hall_painted_roof_lay import closed
from pk_hall_painted_tower import east, west
from pk_hall_painted_walls import EAST_HALL, WATER, WEST_HALL, in_the_dark, laid
from pk_wall_painted_cut import lay_on, solid
from pk_wall_painted_stones import grown

FLOOR = 192
# the lightest tone a stone has in the dusk of a hall, and how much of a stone is seen, by the row its middle is on: dark under
# the roofs, lighter toward the feet
MOST = 3
FALL_WEST = ((122, 0.4), (133, 0.45), (150, 0.62), (166, 0.76), (186, 0.86))
FALL_EAST = ((134, 0.4), (146, 0.5), (158, 0.7), (172, 0.82), (186, 0.88))
# the tower's lowest storey stands out before a hall: so many columns of the wall beside it have its shadow
SHADOW, SHADED = 3, 0.8
# where no stone is a hall is dark, from these rows on in these columns: under its roof, and lower down to the tower's foot
DARK_WEST, DARK_EAST = ((117, 99, 178), (132, 178, 218)), ((131, 311, 369), (142, 283, 311), (132, 298, 306))
# no stone stands out past the outer pillar of the right hall
PAST = 369
# the offsets of the zone the pillars stand on
PILLARS_AT = {'tall-west': 396, 'tall-east': 461, 'short-west': 597, 'short-east': 644}


def hall(stones, fall, places, bay, tower):
    """A wall in its dusk, which ends where its stones do, or behind the tower's lowest storey."""
    rows, columns = np.mgrid[:SCREEN[0], :SCREEN[1]]
    dark = np.any([(rows >= top) & (columns >= first) & (columns < past) for top, first, past in places], 0) & (rows < WATER)
    on = closed(laid(stones, MOST, fall))
    on[:, PAST:] = 0
    on = bay(in_the_dark(on, dark, 0.92))
    stands = solid(tower) & (rows >= FLOOR - 58)
    on[grown(stands, SHADOW), :3] *= SHADED
    on[stands] = 0

    return on


def west_wall():
    return hall(WEST_HALL, FALL_WEST, DARK_WEST, west_bay, west())


def east_wall():
    """The lamp's light is painted down to the last row of its courses."""
    return lamplit(hall(EAST_HALL, FALL_EAST, DARK_EAST, east_bay, east()), EAST_AT[1] + EAST[3] - EAST[1])


def stood(name):
    """A pillar with its middle on an offset of the zone, under its roof."""
    piece = pillar(name)
    height, width = piece.shape[:2]

    return lay_on(np.zeros(SCREEN), piece, PILLARS_AT[name] - CAMERA - width // 2, FLOOR - height)


if __name__ == '__main__':
    kept('low-wall-west', west_wall(), 48)
    kept('low-wall-east', east_wall(), 48)
    kept('low-window', window(), 32)
    for place in PILLARS_AT:
        kept(f'pillar-{place}', lamplit(stood(place)), 32)
    flames = [flame(i, SCREEN) for i in range(len(BENT))]
    for i, burning in enumerate(flames):
        kept(f'oil-bracket-{i}', burning, 20, flames)
