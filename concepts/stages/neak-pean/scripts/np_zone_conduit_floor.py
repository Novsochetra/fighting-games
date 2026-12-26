"""The Conduit's floors of whole painted stones: the walked slabs of chatgpt/rework/d-kit, chosen so that
each floor begins and ends on a joint, over the laterite courses of d-wall, whose ends stand on their
own joints too, so floors of two heights meet in steps of whole stones.
"""
import itertools

import numpy as np

from np_fit import kept_lines
from np_zone_conduit_cells import art
from np_zone_conduit_ground import FROM, TALL, TO

# the wall's courses in the painting: first row, last row, the joints between its stones
COURSES = [
    (0, 22, [51, 104, 146, 212, 236, 304, 343]), (22, 47, [33, 100, 200, 283, 370]),
    (47, 71, [14, 69, 133, 225, 307, 352]), (71, 95, [25, 73, 162, 273, 366]),
    (95, 119, [46, 118, 179, 256, 327]), (119, 143, [32, 79, 128, 245, 274, 353]),
    (143, 167, [16, 95, 159, 210, 262, 306, 374]), (167, 191, [31, 104, 181, 236, 291, 357]),
    (191, 214, [55, 148, 211, 285, 365]), (214, 238, [30, 90, 126, 185, 231, 322]),
    (238, 255, [6, 55, 148, 200, 279, 342]),
]
WIDE = 384
# the slabs of d-kit by their joints; their walked row, their last
SLABS = [(17, 48), (49, 105), (105, 120), (121, 149), (150, 220), (221, 243), (244, 308), (309, 367)]
WALKED, SLAB_FOOT, TUFT = 21, 39, 4
# stones of the wall whose upper edge is as well lit, walked on too: (course, its joint)
LIT = [(0, 104), (0, 146), (0, 236), (3, 25), (3, 73), (5, 79), (5, 274), (7, 31), (7, 181), (7, 236), (8, 148), (9, 30), (9, 231)]
# the narrow steps are d-kit's outer walls: (its columns there, the offset it stands at, its walked row)
PIERS = [((67, 87), 308, 168), ((105, 125), 788, 160), ((335, 355), 804, 160)]
PIER_ROWS, PIER_WIDE = (55, 135), 17
# the floors: first and last offset, the walked row
FLOORS = [(-48, 116, 136), (116, 308, 152), (324, 420, 184), (420, 468, 168), (468, 564, 152), (564, 596, 136),
          (596, 788, 144), (820, 916, 184), (916, 1156, 168)]
# which courses lie under each, and how far the painting is pushed along
UNDER = [(0, 20), (3, 150), (6, 60), (8, 210), (1, 330), (9, 120), (4, 250), (2, 90), (7, 300)]


def stone_of_wall(course, first):
    """One stone with the joints round it, from the painting laid beside itself."""
    top, foot, joints = COURSES[course]
    after = [joint for joint in joints if joint > first] or [joints[0] + WIDE]
    wall = np.hstack([art('d-wall', WIDE, 40, False)] * 2)

    return wall[top:foot + 1, first:after[0] + 1]


def slab(index):
    left, right = SLABS[index]
    kit = art('d-kit', WIDE)[WALKED - TUFT:SLAB_FOOT, left:right + 1].copy()

    return kit


def library():
    """Every stone one may walk on, its first TUFT rows for the moss that stands on it."""
    plain = [slab(i) for i in range(len(SLABS))]
    for course, joint in LIT:
        stone = stone_of_wall(course, joint)[1:]
        plain.append(np.vstack([np.zeros((TUFT, *stone.shape[1:]), np.uint8), stone]))

    return plain


def chosen(width, widths, used, slack=4):
    """The stones that fill `width` best, none of them laid lately."""
    fresh = [i for i in range(len(widths)) if i not in used]
    best = None
    for count in range(1, 7):
        for row in itertools.islice(itertools.permutations(fresh, count), 60000):
            off = abs(sum(widths[i] for i in row) - width)
            if off <= slack and (best is None or off < best[0]):
                best = (off, row)

        if best:
            return best[1]

    return chosen(width, widths, used[2:], slack + 1)


def fitted_row(width, row, stones):
    """The chosen stones side by side, the widest taking up what is over or missing."""
    widest = max(row, key=lambda i: stones[i].shape[1])
    missing = width - sum(stones[i].shape[1] - 1 for i in row) - 1
    out = []
    for i in row:
        stone = stones[i]
        if i == widest:
            stone = stone[:, kept_lines(stone.shape[1], stone.shape[1] + missing)]

        out.append(stone)

    return out


def laid(canvas, piece, left, top):
    """Paints a piece where it is solid, cut off at the canvas's edges."""
    x, y = left - FROM, top
    first, last = max(0, -x), min(piece.shape[1], TO - FROM - x)
    upper, lower = max(0, -y), min(piece.shape[0], TALL - y)
    if first >= last or upper >= lower:
        return

    part = piece[upper:lower, first:last]
    spot = canvas[y + upper:y + lower, x + first:x + last]
    solid = part[..., 3] > 0
    spot[solid] = part[solid]


def courses_under(canvas, floor, under):
    """The wall below a floor, from the joint under its slabs to the screen's foot."""
    (left, right, walked), (course, push) = floor, under
    top = walked + SLAB_FOOT - WALKED - 1
    while top < TALL:
        for joint in COURSES[course][2]:
            for turn in range(-2, 5):
                at = joint + push + turn * WIDE
                stone = stone_of_wall(course, joint)
                if at + stone.shape[1] > left and at < right:
                    laid(canvas, stone, at, top)

        top += COURSES[course][1] - COURSES[course][0]
        course = (course + 1) % len(COURSES)


def pier(columns):
    left, right = columns
    wall = art('d-kit', WIDE)[slice(*PIER_ROWS), left:right]

    return wall[:, kept_lines(right - left, PIER_WIDE)]


def floor(canvas):
    """All the floors, low ones first, so that a higher one's stones stand before them."""
    order = sorted(range(len(FLOORS)), key=lambda i: -FLOORS[i][2])
    for i in order:
        courses_under(canvas, FLOORS[i], UNDER[i])

    stones = library()
    widths = [stone.shape[1] - 1 for stone in stones]
    used = []
    for left, right, walked in FLOORS:
        row = chosen(right - left, widths, used[-9:])
        used.extend(row)
        at = left
        for stone in fitted_row(right - left, row, stones):
            laid(canvas, stone, at, walked - TUFT)
            at += stone.shape[1] - 1

    for columns, left, walked in PIERS:
        laid(canvas, pier(columns), left, walked - 1)
