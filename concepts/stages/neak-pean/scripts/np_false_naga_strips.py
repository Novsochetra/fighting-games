"""The strips of the False Naga's sheet: which painted figure stands in which frame.

Its coil lies in the water and holds still, so the middle of the coil keeps its place from frame to frame;
in a leap, where there is none, the middle between the two feet of its bow does.
"""
from typing import NamedTuple


class Painting(NamedTuple):
    # how many pixels of the painting go into one of the screen's 384 by 216: its coil comes out 59 wide there in
    # every strip
    cell: float
    # the middle of each figure's coil and the row under it, on the painting; of a leap the middle between
    # the feet of its bow, and a row 100 of the screen under its highest
    places: tuple
    # where a cell of each begins, right and down from there: the spot that leaves its eye and the signs on its
    # plates as they were painted (np_false_naga_measure.py)
    starts: tuple
    # its figures lie one over the other
    rows: bool = False
    # from this row down it is always deep in the water, and is left out
    sunk: int = 10_000
    # and left of this column too, where the pool stands up round it and closes over its cut end
    drowned: int = 0


class Pose(NamedTuple):
    painting: str
    figure: int
    # how far it is raised: a leap is set on the water, not on the foot of a coil
    lifted: int = 0


def beside(first, foot, *steps):
    """The coils of a row of figures: the painter set the same coil again so many pixels further on."""
    return ((first, foot), *((first + step, foot) for step in steps))


def row(painting, *figures):
    return [Pose(painting, figure) for figure in figures]


PAINTED = {
    'x-idle': Painting(5.35, beside(321, 808, 508.5, 1018), ((0, 0.53), (0.53, 0.53), (1.6, 0.53))),
    'x-rise': Painting(5.63, beside(293.4, 887.9, 502, 1012), ((1.13, 0.56), (2.25, 1.13), (2.25, 1.13))),
    'x-rise-b': Painting(5.69, beside(461.4, 887.1, 697), ((1.14, 2.28), (2.28, 2.28))),
    'x-rest': Painting(4.27, beside(282.9, 732.9, 448, 963), ((0.43, 0.85), (0.43, 0.85), (1.71, 0.85))),
    'x-rest-b': Painting(5.8, beside(420, 818, 752), ((0.58, 1.16), (1.16, 1.16))),
    'x-slap-a': Painting(6.53, beside(441.1, 907.5, 643), ((1.31, 0), (1.31, 1.96))),
    'x-slap-c': Painting(5.21, beside(393, 679, 677, 1352.5), ((0, 2.08), (1.04, 1.56), (1.04, 0.52))),
    'x-slap-b': Painting(6.4, beside(335.5, 916, 608), ((2.56, 1.28), (2.56, 1.28))),
    'x-bite': Painting(5.35, beside(335, 636.2, 626, 1394), ((0, 1.6), (2.14, 2.14), (1.07, 1.6))),
    'x-bite-b': Painting(5.31, beside(575.3, 636, 904), ((1.59, 2.12), (0, 0))),
    'x-call': Painting(5.5, beside(312.5, 847, 504, 1010), ((0.55, 0), (2.2, 1.1), (0, 0))),
    'x-bolts-b': Painting(5.95, beside(518.6, 889.7, 619), ((2.38, 0.59), (2.38, 0.59))),
    'x-bolts': Painting(5.32, beside(304.6, 872, 482, 966), ((1.06, 1.06), (1.6, 0), (0.53, 0.53))),
    'x-end-a': Painting(5.28, beside(317.8, 859, 495, 991), ((1.06, 2.11), (1.58, 0.53), (1.06, 1.58))),
    'x-hurt': Painting(5.34, beside(334.2, 817.8, 500, 1002), ((2.14, 1.07), (0, 1.07), (2.14, 1.07))),
    'x-over-a': Painting(5.36, beside(317, 873, 489, 985), ((2.14, 0.54), (1.07, 0.54), (1.61, 0.54))),
    'x-over-b': Painting(5.21, beside(300, 817.5, 512, 1024), ((0.52, 0.52), (2.08, 0), (0.52, 1.04))),
    'x-over-c': Painting(5.31, beside(315.6, 873, 492.5, 992), ((2.12, 0.53), (0, 0), (1.59, 1.59))),
    'x-between': Painting(4.9, ((472.8, 428.1), (808.7, 950.7), (1104, 428.1)), ((0, 0.98), (1.96, 0), (0, 0))),
    'x-end-c': Painting(
        4.55,
        ((425.1, 543.2), (1065.1, 543.2), (713.1, 930.3)),
        ((0.45, 1.82), (0.91, 0), (0.91, 1.82)),
        rows=True,
    ),
    'x-fall': Painting(5.0, ((0, 0), (540, 1040), (505, 1440)), ((0, 0), (0, 1), (2, 0)), rows=True, drowned=450),
    'x-jump-a': Painting(6.6, ((631, 1227), (1064, 1227)), ((0, 1.98), (0.66, 0))),
    'x-jump-b': Painting(6.1, ((560, 647), (549, 1344)), ((2.44, 2.44), (1.22, 1.83)), rows=True),
    'x-jump-c': Painting(5.27, ((496, 532), (496, 1182)), ((1.05, 0), (0.53, 0.53)), rows=True),
    'x-jump-d': Painting(6.3, ((472, 608), (475, 1332)), ((1.89, 0), (0, 1.26)), rows=True),
    'x-jump-e': Painting(3.5, ((251.5, 1124), (549.5, 1124)), ((0.35, 1.05), (1.05, 1.4))),
}

LEAPS = 22
# its dead head was painted lying this far under the top of its coil, and it lies on the paving
ON_THE_STONES = 5

STRIPS = {
    # waits and watches; its hood opens (1) and half shuts (2)
    'idle': row('x-idle', 0, 1, 2),
    # 0 dark, bowed; 1 its eye burns; 2 its lowest blades come out, 3 all of them half way; 4 open; 5 between
    # its waking (rest 4) and standing
    'rise': [*row('x-rise', 0, 1), *row('x-rise-b', 0, 1), *row('x-rise', 2), *row('x-between', 1)],
    # 0 winds up, 1 stretches, 2 high, its throat open; 3 snaps forward, 4 has spat
    'bolts': [
        *row('x-bolts', 0),
        *row('x-bolts-b', 0),
        *row('x-bolts', 1),
        *row('x-bolts-b', 1),
        *row('x-bolts', 2),
    ],
    # 0 winds up, 1 half way out, 2 all its length, 3 snapped shut, 4 draws its neck in; 5 between 3 and
    # its waking (rest 4)
    'bite': [
        *row('x-bite', 0),
        *row('x-bite-b', 0),
        *row('x-bite', 1, 2),
        *row('x-bite-b', 1),
        *row('x-between', 2),
    ],
    # 0 its tail rises, 1 as high as its head, 2 over its hood, 3 in a bow; 4 whips over
    'slap': [
        *row('x-slap-c', 0),
        *row('x-slap-a', 0),
        *row('x-slap-c', 1),
        *row('x-slap-a', 1),
        *row('x-slap-c', 2),
    ],
    # 0 sags, 1 falls, 2 lies, 3 lower still and darker, 4 wakes; 5 between 3 and 4
    'rest': [
        *row('x-rest', 0),
        *row('x-rest-b', 0),
        *row('x-rest', 1, 2),
        *row('x-rest-b', 1),
        *row('x-between', 0),
    ],
    # 0 flung back, 1 twisted away, 2 finds its balance
    'hurt': row('x-hurt', 0, 1, 2),
    # 0 bowed and shut, 1 every blade burns, 2 calls
    'call': row('x-call', 0, 1, 2),
    # 0 crouched, 1 half way up, 2 rises, 3 at its height; 4 far over to the front, 5 half way, 6 upright,
    # its arms wide, 7 leans back, 8 far back
    'over': [
        *row('x-over-a', 0),
        *row('x-over-c', 0),
        *row('x-over-a', 1, 2),
        *row('x-over-b', 0),
        *row('x-over-c', 1),
        *row('x-over-b', 1),
        *row('x-over-c', 2),
        *row('x-over-b', 2),
    ],
    # 0 comes up, 1 stands, 2 over the top, 3 its head goes down, 4 the whole bow, its hood at the pool; 5 its blades
    # at the first pool, 6 they leave it, 7 they are on top, 8 only the last of it, 9 a post with its blades
    'leap': [
        Pose(painting, figure, LEAPS)
        for painting in ('x-jump-a', 'x-jump-b', 'x-jump-c', 'x-jump-d', 'x-jump-e')
        for figure in (0, 1)
    ],
    # 0 jolts, 1 bends, 2 hangs; 3 rears up a last time, 4 has fallen, 5 lies flatter; 6 its neck slides
    # under, 7 only its head is left
    'end': [
        *row('x-end-a', 0, 1, 2),
        *row('x-end-c', 0),
        *(Pose('x-end-c', figure, ON_THE_STONES) for figure in (1, 2)),
        *row('x-fall', 1, 2),
    ],
}
