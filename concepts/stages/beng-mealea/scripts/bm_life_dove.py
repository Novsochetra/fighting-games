"""The spotted dove that sits on every hiding place: perched, its head bob, the crouch, the leap and a
flight of six. She faces right; every frame of a set is one size, so she never jumps."""
from bm_inks import CLAY, IRON, OLD_TIMBER, ROOT
from bm_life_dove_rows import BOB, BODY, CROUCH, DEEP, FEET, LEAP, LEVEL, LOWERED, RAISED, RECOVERED, SIT, SPREAD
from bm_life_grid import grid, key, parted, placed, ringed

INKS = key(
    h=OLD_TIMBER[4], H=OLD_TIMBER[5], b=ROOT[4], B=ROOT[5], c=IRON[2], w=ROOT[2], W=ROOT[3], d=ROOT[1],
    t=IRON[2], T=OLD_TIMBER[6], e=IRON[0], k=IRON[1], f=CLAY[2], m=OLD_TIMBER[3],
)
LINE, SOFT = IRON[0], ROOT[1]
# every frame alike, or she would jump as she takes off; her feet stand on its last row
FRAME = (24, 24)

# a beat: the wing, its left upper corner, how much further forward the far one is
BEATS = (
    (RAISED, (3, 0), 5), (SPREAD, (1, 4), 5), (LEVEL, (1, 7), 3), (LOWERED, (6, 10), 4), (DEEP, (7, 10), 3),
    (RECOVERED, (0, 2), 2),
)


def drawn(text):
    return grid(text, INKS)


def standing(text, feet=(7, 11), size=(20, 14)):
    bird = placed(size, [(drawn(FEET), *feet), (drawn(text), 1, feet[1] + 2 - text.strip().count('\n') - 1)])

    return placed(FRAME, [(ringed(bird, LINE, SOFT), 2, FRAME[1] - size[1] - 2)])


def far_wing(wing):
    return grid(wing, {**INKS, 'W': INKS['w'], 'w': INKS['d'], 'h': INKS['m'], 'm': INKS['t'], 'd': INKS['c']})


def leaping():
    """Straight up off her feet with both wings high."""
    bird = placed((22, 22), [(far_wing(RAISED), 7, 0), (drawn(LEAP), 4, 6), (drawn(RAISED), 2, 1)])

    return placed(FRAME, [(ringed(bird, LINE, SOFT), 0, 0)])


def beat(wing, spot, ahead, rise):
    """The far wing is the near one a few steps ahead, in its darker tones."""
    x, y = spot
    bird = placed((22, 20), [(far_wing(wing), x + ahead, y), (drawn(BODY), 3, 8)])
    bird = parted(bird, drawn(wing), spot, INKS['d'])

    return placed(FRAME, [(ringed(bird, LINE, SOFT), 0, rise)])


def pictures():
    return {
        'dove': [standing(SIT), standing(BOB), standing(CROUCH), leaping()],
        'dove-fly': [beat(*wing, rise) for wing, rise in zip(BEATS, (2, 1, 0, 0, 0, 1))],
    }
