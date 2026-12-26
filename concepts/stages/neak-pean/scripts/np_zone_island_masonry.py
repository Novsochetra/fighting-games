"""The Island's two great stones, put together course by course from one painter's walls so that no end of
them is a straight cut: the paving on its two arches (`chatgpt/rework/il-paving`), whose right end steps down
into the old foot of the causeway (`i-paving`), and the
gate's kerb (`il-kerb`) under the coping, the carving and the sunk steps of `i-paving`, one painting of stair
and wall. Every painting lies at the same size, seven of its pixels to one of the game's. Columns and rows
are the piece's own; `CORNER` is the kerb's coping, `STAIR_LEFT` the screen's column its lowest step begins on.
"""
from functools import lru_cache

from np_art import graded, pieces
from np_zone_island_kit import blank, picture_of, reworked, unplummed, values_of

ACROSS = 219
# the noon on the painter's brown stone: honey, a step lighter and a little less red
NOON, REDNESS = (1.2, 1.23, 1.17), 0.72
STAIR_LEFT, CORNER = 226, 36
# (where from, its box, where it lies): the paving's end goes on in the torn end of `i-paving`, whose moulding, course
# and slime lie on the rows of the paving's own, and under the water in courses of its own pier
BEHIND_END = [('pier', (172, 45, 202, 56), (194, 45)), ('pier', (165, 66, 202, 76), (184, 66)),
              ('long', (157, 7, 203, 55), (177, 0))]
BEFORE_END = [('pier', (165, 56, 202, 66), (190, 56)), ('pier', (165, 75, 202, 80), (188, 75))]
# a course of each pier has slipped out of its side, so neither side goes down to the bed on one line
SLIPPED = [('pier', (165, 56, 176, 66), (162, 56))]
# (rows, first column) of what has fallen off it: the course under the moulding from its joint on, and its slime
FALLEN = [((22, 31), 184), ((31, 45), 188)]
# the kerb from the back to the front
KERB = [('pier', (165, 46, 202, 80), (12, 41)), ('pier', (176, 55, 190, 66), (8, 50)), ('low', (14, 16, 156, 67), (17, 21)), ('step', (48, 20, 78, 31), (48, 20)),
        ('step', (6, 0, 48, 34), (6, 0)), ('step', (13, 34, 48, 42), (13, 34)), ('step', (48, 0, 124, 26), (48, 0)), ('long', (86, 0, 122, 26), (124, 0)),
        ('low', (62, 16, 136, 26), (65, 21))]
KERB_SIZE = (160, 76)


def noon(picture):
    return graded(unplummed(picture), NOON, REDNESS)


def largest(name):
    """A painting's great pieces, the largest first, without the crumbs that lie loose about them."""
    return sorted(pieces(reworked(name, ACROSS, 44), gap=0), key=lambda one: -one.width * one.height)


def level(piece):
    """Its top is level: where a joint lets the lake through on its first row, the joint's own dark goes up."""
    values = values_of(piece)
    notch = (values[0, :, 3] == 0) & (values[1, :, 3] > 0)
    values[0, notch] = values[1, notch]

    return picture_of(values)


@lru_cache(maxsize=None)
def torn_ends():
    great = [one for one in pieces(noon(reworked('i-holes', ACROSS, 44)), gap=0) if one.width > 40]

    return dict(zip(('right torn', 'right cracked', 'left torn', 'left cracked'), great))


def lower_kerb():
    """Of `il-kerb` its arch and its walls: its own coping, carving and steps give way to the clearer ones."""
    values = values_of(noon(largest('il-kerb')[0]))
    values[:39, :37] = 0
    values[:24, :75] = 0
    values[:21, 122:] = 0
    values[:16] = 0

    return picture_of(values)


@lru_cache(maxsize=None)
def walls():
    long, step = (noon(level(one)) for one in largest('i-paving')[:2])

    return {'pier': noon(level(largest('il-paving')[0])), 'long': long, 'step': step, 'low': lower_kerb(),
            'torn': torn_ends()['right torn']}


def laid(out, courses):
    for name, box, place in courses:
        out.alpha_composite(walls()[name].crop(box), place)

    return out


def paving():
    whole = values_of(walls()['pier'])
    for (top, foot), left in FALLEN:
        whole[top:foot, left:] = 0

    out = laid(blank(242, whole.shape[0]), BEHIND_END)
    out.alpha_composite(picture_of(whole))

    return laid(out, BEFORE_END + SLIPPED)


def kerb():
    return laid(blank(*KERB_SIZE), KERB)
