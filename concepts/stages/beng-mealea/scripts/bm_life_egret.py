"""The white egret of the moat: standing, looking about, preening, the leap, and a slow flight of six.
She faces right."""
from bm_inks import IRON, LOTUS, MARIGOLD, OLD_TIMBER
from bm_life_egret_rows import BODY, DRAWN, LEAPING, LEGS, PREEN, PREEN_DEEP, PUSHING, TALL
from bm_life_egret_wings import DEEP, FLIGHT, LEVEL, LOWERED, RAISED, RECOVERED, SPREAD, TRAILING
from bm_life_grid import grid, key, parted, placed, ringed

INKS = key(
    D=LOTUS[5], C=LOTUS[4], B=OLD_TIMBER[5], A=OLD_TIMBER[4], a=OLD_TIMBER[3], e=IRON[0], y=MARIGOLD[3],
    Y=MARIGOLD[2], l=IRON[1], L=IRON[2],
)
LINE, SOFT = IRON[1], OLD_TIMBER[3]
FRAME = (34, 34)
# a beat: the wing, its left upper corner, how far ahead the far one is, how high the body rides
BEATS = (
    (RAISED, (6, 0), 8, 1), (SPREAD, (3, 6), 7, 0), (LEVEL, (3, 10), 6, 0), (LOWERED, (11, 13), 4, -1),
    (DEEP, (12, 13), 0, -1), (RECOVERED, (2, 4), 4, 0),
)


def drawn(text):
    return grid(text, INKS)


def far(text):
    return grid(text, {**INKS, 'D': INKS['B'], 'C': INKS['A'], 'B': INKS['a'], 'A': INKS['a']})


def standing(neck, spot):
    """`spot` is where the neck's picture goes on the body's. Her legs are a pixel wide: no line round
    them, or they would be posts."""
    bird = placed((26, 30), [(drawn(BODY), 0, 11), (drawn(neck), *spot)])

    return placed(FRAME, [(drawn(LEGS), 6, 27), (ringed(bird, LINE, SOFT), 3, 4)])


def beat(wing, spot, ahead, rise):
    x, y = spot
    bird = placed((32, 32), [(far(wing), x + ahead, y), (drawn(FLIGHT), 2, 12)])
    bird = parted(bird, drawn(wing), spot, INKS['a'])

    return placed(FRAME, [(drawn(TRAILING), 0, 15 - rise), (ringed(bird, LINE, SOFT), 0, 1 - rise)])


def leaping():
    """Off her feet: both wings rooted at the shoulder, well behind the neck, the far one mostly hidden."""
    bird = placed((32, 32), [(far(RAISED), 7, 3), (drawn(LEAPING), 3, 9)])
    bird = parted(bird, drawn(RAISED), (4, 4), INKS['a'])

    return placed(FRAME, [(drawn(PUSHING), 3, 22), (ringed(bird, LINE, SOFT), 0, 0)])


def pictures():
    return {
        'egret': [standing(TALL, (9, 3)), standing(DRAWN, (9, 6)), standing(PREEN, (8, 6)), standing(PREEN_DEEP, (7, 6))],
        'egret-leap': [leaping()],
        'egret-fly': [beat(*wing) for wing in BEATS],
    }
