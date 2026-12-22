"""The moat shell's long timber once it is down: the last frame of topples/sp-moat-timber.png. It floats by
its thick butt and its thin end is under, so the water takes it away bit by bit and never along one ruled
line; its sun lies in broken runs, its lashing has come loose and weed hangs over it.

Called by sp_zone_moat_shores.py.
"""
import numpy as np

from sp_zone_moat_lib import MOSS, rgb

# rows of the frame: the water's top as the zone's own shallows are laid over it
SURFACE = 120
# the timber's top edge and its thickness by its column, from the thin end that is under to the butt
TOP = ((16, 46, 60, 78, 98, 118, 132, 141), (124.6, 120.4, 117.4, 114.6, 112.6, 111.8, 112.4, 113.2))
THICK = ((16, 60, 100, 130, 141), (5.5, 7, 8.6, 11, 11.6))
# from the shaded side to the lit one, then the same wood wet
WOOD = ['#2c363c', '#4c4744', '#6a5a4c', '#8a745a', '#ac926c', '#d0b88a']
WET = ['#22333c', '#2f4144', '#43504c', '#5c6456', '#7c7c64']
ROPE = ['#4a3c30', '#9c8258', '#dcc896']
FOAM = ['#6a9a8a', '#9ac0a8', '#cfe0c0']
# where the sun lies on its top edge, bare wood between: a column and how far it goes
SUN = ((61, 7), (76, 17), (101, 6), (113, 14), (133, 6))
# streaks a step up or down off its round shade: column, length, how many rows under the top, the step
GRAIN = ((66, 15, 2, -1), (84, 22, 2, 1), (90, 13, 4, -1), (108, 9, 3, 1), (112, 21, 5, -1), (104, 12, 6, 1),
         (122, 14, 2, -1), (129, 9, 6, 1), (72, 9, 4, 1))


def edge_at(x):
    return int(round(np.interp(x, *TOP))), int(round(np.interp(x, *THICK)))


def put(values, x, y, tone):
    values[y, x] = (*rgb(tone), 255)


def round_shade(row, thick):
    return int(np.interp(row / max(1, thick - 1), (0, 0.2, 0.45, 0.7, 1), (4, 3.9, 3, 2, 0.6)))


def lay_wood(values):
    left, right = TOP[0][0], TOP[0][-1]
    for x in range(left, right + 1):
        top, thick = edge_at(x)
        # it is wet from the water up, by a line that wanders
        wet_from = SURFACE - 3 + (0, 0, 1, 1, 0, -1, -1, 0, 1, 0, 0)[x // 5 % 11]
        for row in range(thick):
            step = round_shade(row, thick)
            step += sum(by for at, long, down, by in GRAIN if down == row and at <= x < at + long)
            ramp = WET if top + row >= wet_from else WOOD
            put(values, x, top + row, ramp[int(np.clip(step, 0, len(ramp) - 1))])

    for at, long in SUN:
        for x in range(at, at + long):
            put(values, x, edge_at(x)[0], WOOD[5])


def lay_butt(values):
    """its sawn end, a shade rounded, with one ring in it"""
    right = TOP[0][-1]
    top, thick = edge_at(right)
    for row in range(1, thick - 1):
        put(values, right, top + row, WOOD[4] if row < 4 else WOOD[3])
        put(values, right - 1, top + row, WOOD[5] if row < 3 else WOOD[4 if row < 6 else 2])

    values[top, right] = 0
    values[top + thick - 1, right] = 0
    for row in (3, 4, 5):
        put(values, right - 1, top + row, WOOD[2])


def lay_marks(values):
    """a knot, the stub of a lopped branch and a long split"""
    x, y = 108, edge_at(108)[0] + 4
    for across, down, tone in ((0, 0, 0), (1, 0, 0), (2, 0, 1), (0, 1, 1), (1, 1, 0), (-1, 0, 3), (0, -1, 4), (1, -1, 4), (3, 0, 4)):
        put(values, x + across, y + down, WOOD[tone])

    x, y = 76, edge_at(76)[0]
    for row, tones in enumerate(((5, 5, 3), (4, 3, 1), (4, 3, 1))):
        for across, tone in enumerate(tones):
            put(values, x + across - (row == 0), y - 3 + row, WOOD[tone])

    for x in range(116, 131):
        put(values, x, edge_at(x)[0] + 3 + (x > 124), WOOD[1])


def lay_rope(values):
    """what is left of its lashing: three slack turns, each at its own slant, and one end adrift"""
    for x, slant, last, tone in ((62, 2, 5, 2), (66, 3, 4, 1), (70, 2, 6, 2)):
        for row in range(last):
            across = x + row // slant
            top = edge_at(across)[0]
            put(values, across, top + row, ROPE[tone if row < 3 else tone - 1])
            put(values, across + 1, top + row, ROPE[0] if row else WOOD[4])

    for x, y in ((61, 117), (60, 117), (59, 118), (58, 119), (57, 119), (56, 119), (55, 118), (54, 118), (53, 119)):
        put(values, x, y, ROPE[2 if x % 4 else 1])


# a tuft of the moat's weed caught over the butt: a row of steps of the moss a line, from one over its top edge
WEED = ('....33.......',
        '.33333323....',
        '3223231223...',
        '21221021.12..',
        '.1.2101..1...',
        '.1.110.0.0...',
        '...10..0.....',
        '...100.......',
        '....10.......',
        '....11.......')


def lay_weed(values):
    for down, row in enumerate(WEED):
        for across, step in enumerate(row):
            x = 113 + across
            y = edge_at(x)[0] - 1 + down
            if step != '.' and y <= SURFACE:
                put(values, x, y, MOSS[int(step)])


def lay_foam(values):
    """where the water laps up over it"""
    for x, y, long, tone in ((48, 119, 5, 1), (74, 119, 9, 2), (77, 118, 4, 1), (99, 119, 6, 1), (113, 119, 8, 2),
                             (116, 118, 3, 1), (134, 119, 10, 2), (138, 118, 6, 1), (142, 117, 2, 0)):
        for across in range(long):
            put(values, x + across, y, FOAM[tone])


def afloat(width, height):
    values = np.zeros((height, width, 4))
    for lay in (lay_wood, lay_butt, lay_marks, lay_rope, lay_weed, lay_foam):
        lay(values)

    return values
