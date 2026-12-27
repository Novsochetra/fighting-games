"""The storm over the gold of the Garuda Court (`court/storm-evening`), out of `court-scene`, and the calm evening after the fight
(`court/calm-evening`), out of `wall-far-3`, the sky over the great wall.

    ~/flux3-env/bin/python pk_court_painted_sky.py
"""
import numpy as np

from pk_court_painted_cut import SCENE
from pk_court_painted_sky_west import leaning
from pk_court_painted_wood import as_in_the_gap, far_wood
from pk_hall_painted_seam import NEVER, differing, way
from pk_hall_painted_sky import in_few
from pk_wall_painted_cut import LUMA, flip, lay_on, painting
from pk_wall_painted_save import save
from pk_wall_painted_stones import parts

# the plate, and which of its columns is the locked screen's first
PLATE, FIRST = (504, 216), 114
# columns of the painting that are open sky from the storm's foot down to the far trees, and the first row of those
OPEN, TREES_FROM = slice(258, 270), 117
# a streak of cloud crosses the whole gap there: these rows go from the one before to the one after
STREAK = (91, 100)
# the wall hides the sky up to this column, from the first row of its cornice on
WALL, CORNICE = 254, 41
# the line between the storm as painted and what is beside it begins in one of so many first columns
# and runs on no more than so many rows over the cornice
LEFT, NEAR = 40, 10
# the gable of the scene's rest house by its rows, and the columns it hides in each; from the last on the open sky goes on
GABLE = ((52, 60, 63, 68, 73, 79, 82), (306, 299, 295, 290, 281, 273, 270), (311, 318, 322, 325, 334, 342, 344))
# the storm is as warm as that of the Fallen Galleries, and no plum; past this light it is open sky, as painted
WARMER, FROM, UNTIL = (1.04, 1.2, 1.2), 100, 150
COLOURS = (26, 34)
CALM, CALM_ROWS = 'wall-far-3', 128
# the columns of that sky two far towers stand before, from this row on
TOWERS, TOWERS_FROM = ((230, 250), (268, 280)), 114
# the screen's columns of the hole's foot, where the far wood is seen; the screen's first column on the plate in the fight; its colours
FOOT, SCREEN, WOOD_COLOURS = (150, 226), 110, 12


def open_sky(art):
    """One colour a row, as it is painted in the gap beside the house, and on down as at its last clear row."""
    rows, (first, last) = np.median(art[:, OPEN], 1), STREAK
    share = np.linspace(0, 1, last - first + 1)[:, None]
    rows[first:last + 1] = rows[first] + (rows[last] - rows[first]) * share

    return rows[np.minimum(np.arange(PLATE[1]), TREES_FROM - 1)]


def warmed(art):
    share = np.clip((art @ LUMA - FROM) / (UNTIL - FROM), 0, 1)[..., None]

    return art * (np.array(WARMER) * (1 - share) + share)


def evening():
    """The scene's sky without its house: what the gable hides goes on from beside it."""
    art = painting(SCENE).copy()
    clear, rows = open_sky(art), GABLE[0]
    for row in range(rows[0], rows[-1]):
        left, past = (int(np.interp(row, rows, side)) for side in GABLE[1:])
        art[row, left:past] = art[row, past]
    art[rows[-1]:] = clear[rows[-1]:, None]

    return warmed(art)


def behind_the_wall(sky):
    """The part right of the wall, to and fro: each time it goes on from its own edge."""
    part = sky[:, WALL:]
    row = np.concatenate([flip(part), part, flip(part), part, flip(part)], 1)
    first = 3 * part.shape[1] - (FIRST + WALL)

    return row[:, first:first + PLATE[0]]


def plate(sky):
    """The storm over the wall as it is painted, and round it the part beside the wall, joined along the storm's own streaks."""
    other = behind_the_wall(sky)
    base, hidden = other.copy(), np.zeros(other.shape[:2], bool)
    base[:, FIRST:FIRST + sky.shape[1]] = sky
    hidden[:, :FIRST] = hidden[CORNICE:, :FIRST + WALL] = True

    seen = np.zeros(hidden.shape, bool)
    seen[:CORNICE - NEAR, FIRST + LEFT:FIRST + WALL] = True
    cost = np.where(hidden | seen, NEVER, differing(base, other))
    top, foot = np.zeros(hidden.shape, bool), np.zeros(hidden.shape, bool)
    top[0, FIRST:FIRST + LEFT], foot[-1, FIRST + WALL:] = True, True
    sides = parts(~way(cost, top, foot)[0])
    taken = np.isin(sides, np.unique(sides[hidden]))

    return np.where(taken[..., None], other, base)


def calm():
    """The camera is locked by then: past the screen's sides it only goes back."""
    art = painting(CALM).copy()
    for left, past in TOWERS:
        half = (past - left) // 2
        art[TOWERS_FROM:, left:left + half] = flip(art[TOWERS_FROM:, left - half:left])
        art[TOWERS_FROM:, left + half:past] = flip(art[TOWERS_FROM:, past:past + half])
    art[CALM_ROWS:] = art[CALM_ROWS - 1]
    beyond = PLATE[0] - FIRST - art.shape[1]

    return np.concatenate([flip(art[:, :FIRST]), art, flip(art[:, -beyond:])], 1)


def wooded(sky):
    """The far wood in the colours of the near one stands at the foot of the hole, where the storm's own layer of it was."""
    left, past = FOOT
    wood = far_wood(as_in_the_gap)[:, left:past]
    whole = np.ones(wood.shape[:2], bool)

    return lay_on(sky, in_few(wood[..., :3], whole & (wood[..., 3] > 0), WOOD_COLOURS), left + SCREEN, 0)


def in_colours(sky):
    dark = sky @ LUMA < FROM

    return in_few(sky, dark, COLOURS[0], True) + in_few(sky, ~dark, COLOURS[1])


if __name__ == '__main__':
    save('storm-evening', leaning(in_colours(plate(evening()))), sum(COLOURS), 'court')
    save('calm-evening', wooded(in_colours(calm())), sum(COLOURS) + WOOD_COLOURS, 'court')
