"""The hoist's head on the Lion Terrace (`dress/te-hoist-head.png`): sheer legs of the hoist's own
weathered timber, crossed and lashed well over the shaft, each pole run on past the crossing to an end of
its own; a block hanging from the lashing, and a boom lashed across them that reaches out over the court.
The hoist's rope runs up to that block (`ropeTop` of `brickHoist` in sambor-prei-kuk-rides.js).

Laid in pixels of its own from the zone's left wall, 12 to the right of the world's: the left foot stands
off the screen, the right one on the step beside the shaft, both on the walk line of the step (176).
"""
import numpy as np

# the hoist's wood and its lashings (sp-hoist.png)
OUTLINE, DARK, SHADE, MID, LIGHT, LIT = (39, 53, 72), (48, 60, 75), (91, 96, 87), (106, 88, 74), (164, 140, 117), (199, 170, 135)
END_GRAIN = [(238, 214, 170), (212, 180, 136), (150, 122, 96)]
ROPE = [(228, 170, 85), (194, 125, 64), (90, 49, 46)]
SHADOW = (24, 40, 48, 118)

LEFT, TOP, RIGHT, FLOOR = -32, 14, 80, 176
# feet and the ends past the crossing, as (x, y): they cross at y 66, and end at heights of their own
LEGS = [((-14, FLOOR), (39.5, 18)), ((52, FLOOR), (12, 23))]
# which way each pole was sawn: rows its end drops from one side of it to the other
SAWN = (4, -3)
CROSS = (24, 72)
BRACE_Y, BOOM = 92, 57
RNG = np.random.default_rng(7)


def leg_x(leg, y):
    (x0, y0), (x1, y1) = leg

    return x0 + (x1 - x0) * (y - y0) / (y1 - y0)


# a round pole lit from the upper left, as wide as the hoist's own posts are deep
POLE = [OUTLINE, LIT, LIT, LIGHT, LIGHT, MID, SHADE, DARK, OUTLINE]


def put(out, x, y, tone):
    if 0 <= x - LEFT < out.shape[1] and 0 <= y - TOP < out.shape[0]:
        out[y - TOP, x - LEFT] = tone if len(tone) == 4 else (*tone, 255)


def timber_row(out, y, centre, skip):
    """One row of a pole: outline, lit edge, its grain, shade, outline; `skip(i)` where its end is sawn off."""
    left = int(round(centre - len(POLE) / 2))
    for i, tone in enumerate(POLE):
        if not skip(i):
            put(out, left + i, y, tone)

    # the grain: now and then a split in its lit face, a darker knot in its middle
    for at, odds, tone in ((3, 0.16, MID), (5, 0.1, DARK)):
        if RNG.random() < odds and not skip(at):
            put(out, left + at, y, tone)


def pole(out, leg, sawn):
    """a pole from its sawn end to its foot, the end's pale grain turned up to the sun"""
    (_, foot), (_, end) = leg
    drop = [round(sawn * i / 8) if sawn > 0 else round(-sawn * (8 - i) / 8) for i in range(9)]
    for y in range(end, foot + 1):
        timber_row(out, y, leg_x(leg, y), lambda i, y=y: y < end + drop[i])

    for i in range(9):
        for row, tone in enumerate(END_GRAIN):
            y = end + drop[i] + row
            put(out, int(round(leg_x(leg, y) - 4.5)) + i, y, OUTLINE if i in (0, 8) else tone)


def lash(out, y, centre, rows=3):
    for row in range(rows):
        span = range(int(round(centre)) - 5, int(round(centre)) + 6)
        for i, x in enumerate(span):
            if 0 <= x - LEFT < out.shape[1] and out[y + row - TOP, x - LEFT, 3]:
                edge = i in (0, len(span) - 1) or row == rows - 1
                put(out, x, y + row, ROPE[2 if edge else int((i - row) % 3 == 0)])


def crossing(out):
    """the two poles bound where they cross: turns of rope round both, aslant, a paler one over them"""
    for y in range(58, 74):
        solid = np.nonzero(out[y - TOP, :, 3])[0]
        first, last = solid.min() + LEFT, solid.max() + LEFT
        for x in range(first - 1, last + 2):
            turn = (y * 2 + (x - first)) % 6 if y < 66 else (y * 2 - (x - first)) % 6
            edge = x in (first - 1, last + 1) or y in (58, 73)
            put(out, x, y, ROPE[2 if edge or turn == 5 else 1 if turn > 2 else 0])

    # its loose end
    for row in range(7):
        put(out, last + 1 + row // 3, 71 + row, ROPE[1 if row % 2 else 0])


def boom(out):
    """a spar lashed across both legs, its long end out over the court with a tie left on it"""
    left = int(leg_x(LEGS[0], BRACE_Y)) - 9
    for x in range(left, BOOM):
        for row, tone in enumerate([OUTLINE, LIT, LIGHT, MID, DARK, OUTLINE]):
            put(out, x, BRACE_Y + row, tone)

        if RNG.random() < 0.12:
            put(out, x, BRACE_Y + 2, MID)

    for row, tone in enumerate((OUTLINE, END_GRAIN[0], END_GRAIN[1], END_GRAIN[1], END_GRAIN[2], OUTLINE)):
        put(out, BOOM, BRACE_Y + row, tone)
        put(out, BOOM + 1, BRACE_Y + row, OUTLINE if 0 < row < 5 else (0, 0, 0, 0))


def block(out):
    """The pulley block hanging under the crossing, the rope going down from its sheave."""
    x, y = CROSS
    for dy in range(3):
        put(out, x, y + dy, ROPE[1])

    # its cheeks of timber round a dark sheave, the rope coming off its far side
    for dy in range(3, 13):
        width = 3 if dy in (3, 12) else 4
        for dx in range(-width, width + 1):
            put(out, x + dx, y + dy, OUTLINE if abs(dx) == width or dy in (3, 12) else (LIT if dx < -1 else LIGHT if dx < 1 else SHADE))

    for dy, dx in ((6, -1), (6, 0), (6, 1), (7, -2), (7, 2), (8, -2), (8, 2), (9, -1), (9, 0), (9, 1)):
        put(out, x + dx, y + dy, DARK)

    for dx in range(3):
        put(out, x - 1 + dx, y + 12, ROPE[1])


def feet(out):
    for (x, _), _ in LEGS:
        for dy, reach in ((0, 7), (1, 6)):
            for dx in range(-reach, reach + 2):
                column = x + dx - LEFT
                if 0 <= column < out.shape[1] and not out[FLOOR + 1 + dy - TOP, column, 3]:
                    out[FLOOR + 1 + dy - TOP, column] = SHADOW


def hoist_head():
    out = np.zeros((FLOOR + 3 - TOP, RIGHT - LEFT, 4), np.uint8)
    # the right leg lies over the left one where they cross, as it is the nearer
    for leg, sawn in zip(LEGS, SAWN):
        pole(out, leg, sawn)

    boom(out)
    for leg in LEGS:
        for y in (BRACE_Y - 3, BRACE_Y + 5, 154):
            lash(out, y, leg_x(leg, y))

    crossing(out)
    block(out)
    feet(out)

    return out
