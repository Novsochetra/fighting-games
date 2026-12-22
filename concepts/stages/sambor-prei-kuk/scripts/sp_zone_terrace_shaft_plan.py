"""How the wall the last hoist rises along is laid out (sp_zone_terrace_shaft.py): its bands and how far down each
reaches, the day that comes down on it, and where its roots and its crack run. Rows count down from the shaft's top.
"""
import numpy as np

from sp_zone_terrace_shaft_bond import ROWS, WIDTH, Bond

BIG = Bond('red', (7, 8), (11, 20), 0.55)
# three courses of it up behind the terrace's fallen stones, to end where the band under them starts
EVEN = Bond('red', (8, 8), (11, 20), 0.55)
FINE = Bond('fine', (5, 6), (8, 16), 0.5)
LATERITE = Bond('laterite', (12, 18), (18, 40), 0.8, 0.12)
# how far down each band reaches, span by span: (the span's end, its last row)
BIG_FOOT = [(26, 254), (58, 270), (84, 246), (122, 278), (146, 262), (170, 248), (214, 264), (268, 272),
            (296, 256), (330, 286), (356, 262), (384, 278)]
FINE_FOOT = 424
STRING_GONE = [(92, 122), (304, 318)]
# the string course row by row: a fillet, a roll, a groove and a drip
PROFILE = [2.4, 0.9, -1.8, 1.6, 0.7, -0.4, -1.6, -3.0, 0.2, -2.4]
LATERITE_FOOT = [(26, 498), (72, 512), (110, 497), (142, 514), (190, 500), (232, 513), (296, 520), (330, 503), (384, 512)]
DOOR = (172, 286)
# the day down the shaft, row by row: (row, its left side, its right side)
DAY = [(0, -40, 420), (118, 60, 330), (262, 106, 288), (424, 150, 252), (560, 172, 222), (684, 184, 206)]
ROOTS = [
    # the great one: in over the terrace's stones from the right, across the whole wall, and in by the laterite
    [(402, 18, 14), (386, 42, 13.4), (373, 70, 12.8), (361, 98, 12.2), (351, 128, 11.6), (328, 160, 11), (290, 186, 10), (246, 210, 9.4), (206, 226, 9), (166, 246, 8.4),
     (132, 278, 7.8), (112, 318, 7), (98, 366, 6.2), (72, 410, 5.4), (60, 452, 4.6), (58, 484, 3.2), (62, 512, 1.4)],
    [(300, 178, 5), (288, 208, 4.4), (284, 246, 3.6), (292, 286, 2.8), (280, 330, 2.2), (286, 372, 1.4), (280, 402, 0.7)],
    [(170, 243, 4.6), (152, 262, 4), (158, 292, 3.2), (150, 322, 2.4), (156, 352, 1.6), (152, 376, 0.7)],
    [(110, 322, 3.6), (84, 336, 3), (58, 338, 2.4), (38, 354, 1.8), (30, 384, 0.8)],
    [(358, 112, 4.6), (366, 138, 4.4), (377, 168, 4), (380, 210, 3.5), (374, 256, 2.8), (366, 300, 2), (372, 340, 0.8)],
    [(52, 76, 3.4), (49, 88, 4.2), (42, 116, 4.4), (36, 146, 3.8), (22, 172, 3), (26, 206, 2.2), (14, 240, 1.4), (18, 262, 0.7)],
    [(98, 366, 3), (112, 392, 2.4), (108, 420, 1.8), (118, 446, 1), (114, 462, 0.6)],
]
CRACK = [
    (146, 119), (146, 134), (156, 134), (156, 148), (164, 148), (164, 163), (178, 163), (178, 178), (184, 178), (184, 200),
    (196, 200), (196, 216), (190, 216), (190, 238), (202, 238), (202, 254), (210, 254), (210, 268), (218, 268), (218, 280),
]


def day_at(x, y):
    """how deep in the day a spot is: 0 outside it, 1 well inside"""
    rows, lefts, rights = zip(*DAY)
    # it leans, as the sun does
    left, right = np.interp(y, rows, lefts), np.interp(y, rows, rights)
    inside = min(x - left, right - x) / 26

    return float(np.clip(inside, 0, 1))


def light(x, y):
    """0 to 1: the deep of the shaft at its foot, the noon at its top, less of it toward the sides"""
    up = 1 - y / ROWS
    sides = 1 - 0.24 * (abs(x - 196) / 196) ** 1.6
    day = day_at(x, y)

    return (0.27 + 0.3 * up ** 1.2) * sides + (0.11 + 0.13 * up) * (0.55 * (day > 0.05) + 0.45 * (day > 0.7))


def step_of(spans):
    return lambda x: next(foot for end, foot in spans if x < end)


def belly(x, y):
    """how far a course has sunk where the wall bellies out"""

    return round(6.5 * np.exp(-((x - 236) / 58) ** 2 - ((y - 214) / 46) ** 2) + 4 * np.exp(-((x - 52) / 36) ** 2 - ((y - 168) / 40) ** 2))


def moulded(top):
    """the string course, stone by stone, some of them fallen but for their beds"""
    x = 0
    for long in (34, 27, 41, 19, 36, 48, 23, 38, 30, 44, 26, 40):
        gone = any(a < x + long / 2 < b for a, b in STRING_GONE)
        for column in range(x, min(WIDTH, x + long)):
            light_here = light(column, FINE_FOOT) * 9 + 0.6 + (long % 5 - 2) * 0.2
            for row, step in enumerate(PROFILE):
                chipped = row < 2 and (column * 7 + long) % 23 < 2
                if not gone or row > 6:
                    top.put(column, FINE_FOOT + row, light_here + step - 2.2 * chipped - 2.4 * (column == x + long - 1), 'pale')

        x += long
