"""The poles that older scripts drew pixel by pixel in the later scenes, laid over with lengths of the painted old bamboo:
the cliff walk's timbers and the hoist's posts, landings and crane. A pole is laid along the very line the drawn one
took, so nothing round it moves. Run last, after pb_later_wood.py; what each picture was before is kept in the cache.

    ~/flux3-env/bin/python -B pb_poles_over.py
"""
import numpy as np

from pb_art import save
from pb_bamboo_sheet import through_pixelize
from pb_layers_day_cliff import FROM
from pb_pole_layer import Poles, mine, sunned
from pb_rides_ends import FLOOR
from pb_rides_hoist_dressing import LANDINGS
from pb_rides_hoist_wall import DECK, LANDING
from pb_rides_landing import GUIDES, THICK

WELL_LEFT = 232


def joints(height, seed):
    """the rows the drawn guide post was bound on, and how many turns of rope, as pb_rides_landing.guide_post chose"""
    random = np.random.default_rng(seed)
    row = int(random.integers(20, 60))
    while row < height - 16:
        yield row + 7, int(random.integers(2, 5)) * 2 + 1
        row += int(random.integers(76, 150))


def guide(poles, x, rows, seed, turned):
    """one of the two posts the hoist runs between, its first row and last"""
    poles.pole((x, rows[0]), (x, rows[1] - 1), THICK, turned)
    for row, tall in joints(rows[1] - rows[0], seed):
        poles.rope(x - 1, rows[0] + row, THICK + 2, tall)


def stubs(poles, height, seed=5):
    """the short beams that hold the posts off the rock, on the rows pb_rides_landing.guides chose"""
    random = np.random.default_rng(seed)
    for number, x in enumerate(GUIDES):
        row = int(random.integers(30, 80))
        while row < height - 20:
            left = x + (-20 if number == 0 else THICK - 2)
            poles.pole((left, row + 1), (left + 21, row + 1), 6, turned=bool(row % 2))
            row += int(random.integers(150, 230))


def landings(poles):
    for left, right, inner in LANDINGS:
        for x in (left + 14, right - 44):
            ends = ((x + 26, x) if inner == 'left' else (x, x + 26))
            poles.pole((ends[0], LANDING + 12), (ends[1], LANDING + 45), 5)
        poles.pole((left + 3, LANDING + 6), (right - 4, LANDING + 6), 7)
    for x, tall in ((164, 58), (508, 62)):
        poles.pole((x, LANDING - tall), (x, LANDING - 1), 6)
        poles.rope(x - 1, LANDING - tall + 5, 8, 7)


def hoist():
    wall = Poles('ride/pb-hoist-wall', mine)
    stubs(wall, len(wall.before))
    landings(wall)
    for number, x in enumerate(GUIDES):
        guide(wall, x, (0, len(wall.before)), 5 + number, number == 1)
    yield wall

    deep = Poles('ride/pb-hoist-posts', mine)
    for number, x in enumerate(GUIDES):
        guide(deep, 100 + x - DECK, (0, FLOOR), 25 + number, number == 1)
    yield deep

    for name, left in (('foot', DECK - 100), ('back', WELL_LEFT)):
        part = Poles('ride/pb-hoist-foot' if name == 'foot' else 'ride/pb-well-back', mine)
        for number, x in enumerate(GUIDES):
            part.pole((x - left, 0), (x - left, len(part.before) - 1), THICK, number == 1)
        yield part


def crane():
    out = Poles('ride/pb-well-crane', mine)
    out.pole((1, 4), (1, 107), 5)
    out.pole((0, 4), (123, 4), 5, turned=True)
    out.rope(0, 3, 7, 9)
    yield out


def rails():
    """the rail over the hoist's floor, the same in each of its pictures"""
    for look in range(8):
        out = Poles(f'ride/pb-hoist-{look}', mine)
        out.pole((33, 73), (93, 73), 6)
        yield out


def canvas(colours):
    """the shelter's cloth: light, and far less yellow than the shine on its posts"""
    return (colours.min(axis=2) > 120) & (colours[..., 0] > 170)


def shelter():
    """the two posts of the stair's shelter, behind its cloth"""
    out = Poles('dress/st-shelter', sunned, kept=canvas)
    out.pole((27, 12), (27, 69), 7)
    out.pole((122, 12), (122, 69), 7, turned=True)
    yield out


def cliff():
    """the pole of the plank walk on its two struts, and the props of its second run"""
    at = lambda offset: offset - FROM
    out = Poles('cliff-face', sunned)
    out.pole((at(-256), 148), (at(-216), 119), 5)
    out.pole((at(-137), 152), (at(-178), 119), 5, turned=True)
    out.pole((at(-258), 114), (at(-136), 116), 5)
    for x, y in ((-219, 113), (-182, 114)):
        out.rope(at(x), y, 8, 6)
    for i, (x, foot) in enumerate(((-92, 156), (-50, 163), (-9, 152))):
        out.pole((at(x), 128), (at(x), foot - 2), 5, turned=i == 1)
        out.rope(at(x) - 1, 129, 7, 6)
    yield out


def underground():
    return [*hoist(), *rails(), *crane()]


def sunlit():
    return [*shelter(), *cliff()]


INKS = 8
SCENES = {'bamboo-hoist': underground, 'bamboo-cliff': sunlit}


if __name__ == '__main__':
    for name, build in SCENES.items():
        for poles in through_pixelize(name, INKS, build):
            save(poles.picture(), poles.path)
