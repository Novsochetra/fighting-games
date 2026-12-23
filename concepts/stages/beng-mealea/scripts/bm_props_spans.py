"""The old span: silver-grey boards that look as if they would hold, and drop. Two sheets, both in the
engine's own frames: `span_sheet` (66 x 87, anchor 33,8: whole, shaking, falling, lying) for one alone,
and `run_sheet` (66 x 84, anchor 33,30, eight frames a place, the last frame lying) for a run of them."""
import numpy as np

from bm_props_bits import beam, splintered
from bm_props_breaks_camp import in_a_row
from bm_props_matter import blank, lay, put
from bm_props_parts import knot, shaded
from bm_props_shapes import crack
from bm_props_spans_down import GREY, WIDE, falling, lichen, lying, stub
from bm_props_wood import board, log

def ragged(patch, seed):
    """The ends of a board gone soft: a notch in each, the grain open behind it."""
    random = np.random.default_rng(seed)
    for side, inward in ((0, 1), (-1, -1)):
        row = int(random.integers(1, patch.shape[0] - 1))
        for step in range(int(random.integers(2, 5))):
            patch[row, side + inward * step if inward > 0 else side - step] = np.nan if step == 0 else 0.1

    return patch


# where each place's boards meet, and how far each lies up: no two places of a run are the same three
LAID = (
    ((0, 27, 0), (22, 48, 1), (44, 66, 0)),
    ((0, 18, 1), (15, 46, 0), (42, 61, 0)),
    ((3, 36, 0), (31, 50, 1), (47, 66, 1)),
    ((0, 22, 0), (19, 38, 0), (35, 66, 1)),
)


def boards(out, seed, y):
    """Three long grey boards lying along the span: the new decks show their boards' ends instead."""
    random = np.random.default_rng(seed)
    for i, (left, right, up) in enumerate(LAID[seed % len(LAID)]):
        face = board(right - left, 7, 11 + seed * 5 + i, base=0.72 - 0.05 * (i % 2), streak=0.3)
        face[1, 1:-1] = np.where((np.arange(right - left - 2) + seed) % 11 == 4, 0.64, 0.97)
        put(out, ragged(face, seed * 7 + i), GREY, left, y - up)
        split_along(out, left + int(random.integers(3, 8)), y + 3 - up, int(random.integers(6, right - left - 8)))
        for nail in (left + 3, right - 4):
            out.light[y + 2 - up, nail], out.ink[y + 2 - up, nail] = 0.2, 'iron'

    return notched(out, int(random.integers(10, 56)), y)


def split_along(out, x, y, long):
    """The grain opened along a board: a dark line, its lower lip lit."""
    out.light[y, x:x + long] = np.minimum(out.light[y, x:x + long], 0.18)
    out.light[y + 1, x + 1:x + long - 1] = 0.92


def notched(out, x, y):
    """A bite gone from the walk's upper edge."""
    bite = np.array(((np.nan, np.nan, np.nan, 0), (0, np.nan, np.nan, 0.1), (0.86, 0, 0, 0.6)))
    out.light[y - 1:y + 2, x:x + 4] = bite
    out.ink[y - 1:y + 2, x:x + 4] = np.where(np.isnan(bite), '', GREY)

    return out


def creeper(out, x, y, long, seed):
    random = np.random.default_rng(seed)
    column = x
    for step in range(long):
        column += int(random.choice((-1, 0, 0, 0, 1)))
        out.light[y + step, column], out.ink[y + step, column] = 0.5 - 0.02 * step, 'leaf'
        if step % 3 == 1:
            side = column + (1 if step % 2 else -1)
            out.light[y + step, side], out.ink[y + step, side] = 0.8, 'leaf'

    return out


def braced(out, top):
    for start, end in (((17, top + 12), (2, top + 27)), ((48, top + 12), (63, top + 27))):
        beam(out, start, end, 4.6, GREY, 7, base=0.44)

    return out


def whole(height, top, struts=True, seed=0):
    random = np.random.default_rng(seed + 20)
    out = blank(WIDE, height)
    if struts:
        braced(out, top)

    put(out, log(WIDE, 7, 3 + seed, base=0.56, streak=0.24), GREY, 0, top + 5)
    for _ in range(2):
        crack(out.light, (int(random.integers(12, 56)), top + 6), int(random.integers(4, 7)), seed + 4)

    boards(out, seed, top)
    shaded(out, (1, top + 7, WIDE - 1, top + 8), 0.2)
    for x in ((4, 58), (4,), (20, 58), (4, 40))[seed % 4]:
        knot(out, x, top + 5)

    for x, long in (((25, 9), (53, 5)), ((12, 6),), ((44, 11), (49, 6)), ((30, 5), (9, 8)))[seed % 4]:
        creeper(out, x, top + 12, long, 5 + seed)

    return lichen(out, 13 + seed * 3, 3 + seed % 3)


# how the two halves of the beam and the boards on them sag, by place: (from, to) from the deck's top
JUMPED = (
    (((0, 3), (28, 6)), ((65, 3), (44, 5)), ((22, 5), (47, 6))),
    (((0, 4), (20, 4)), ((65, 5), (47, 7)), ((17, 3), (45, 7))),
    (((3, 3), (34, 7)), ((65, 2), (50, 4)), ((31, 6), (52, 4))),
    (((0, 3), (22, 5)), ((65, 3), (37, 7)), ((20, 6), (39, 5))),
)


def shaking(height, top, struts=True, seed=0):
    """The beam gone in the middle, its boards jumped up on both sides of the break."""
    out = blank(WIDE, height)
    if struts:
        braced(out, top)

    middle = 33 + (0, -5, 6, 2)[seed % 4]
    beam(out, (0, top + 8), (middle, top + 11), 6.4, GREY, 3 + seed, base=0.56, streak=0.2)
    beam(out, (WIDE - 1, top + 8), (middle - 1, top + 11), 6.4, GREY, 4 + seed, base=0.56, streak=0.2)
    for i, (start, end) in enumerate(JUMPED[seed % 4]):
        beam(out, np.add(start, (0, top)), np.add(end, (0, top)), 6, GREY, 11 + seed * 5 + i, base=0.7, streak=0.3)

    splintered(out, (middle - 1, top + 12), (1, 0.4), 1 + seed, 4)
    creeper(out, (22, 12, 44, 30)[seed % 4], top + 14, 9 - seed, 5)

    return lichen(out, 13 + seed * 3, 3)


def span_sheet(seed=0):
    return in_a_row([whole(87, 8, seed=seed), shaking(87, 8, seed=seed), falling(87, 8, 0.45), lying(87, 8)])


def place_frames(place, places):
    height, top = 84, 30
    ends = []
    for swing in (-1, 0, 1):
        frame = blank(WIDE, height)
        if place == 0:
            lay(frame, stub(height, top, swing))

        if place == places - 1:
            lay(frame, stub(height, top, -swing, True))

        ends.append(frame)

    down = [falling(height, top, share, place) for share in (0.15, 0.55, 1)]

    return [whole(height, top, False, place + 1), shaking(height, top, False, place + 1), *down, *ends]


def run_sheet(places=3):
    frames = [frame for place in range(places) for frame in place_frames(place, places)]

    return in_a_row([*frames, lying(84, 30)])
