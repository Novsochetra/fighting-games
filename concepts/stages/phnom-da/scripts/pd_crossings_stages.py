"""The ferry's two landings, from `pd-canal-banks` on its own pixels: the levee's stage with its
rope post, lamp and sacks, and the village's under a thatch roof. The painting's deck shows its top;
here only the planks' ends are left, so the walk line is their lit edge."""
import numpy as np

from pd_crossings_boats import burn
from pd_crossings_tools import (
    GLASS, bar, blank, cut, dot, few, graded, is_near, lamplit, lay, own, side_by_side,
)

# the painting's walk line; both stages keep 32 rows under it, down to the screen's foot
WALK = 102
UNDER = 32
# the rope posts stand 82 over the deck in the painting: this many rows of plain shaft go
SHAFT = (42, 64)
ABOVE = WALK - (SHAFT[1] - SHAFT[0]) - 12
INK = (15, 18, 34)
POLE = [(156, 140, 102), (104, 98, 70), (62, 74, 58)]
FLAMES = [
    ['..a..', '..b..', '.bcb.', '.cdc.', '.bcb.'],
    ['.....', '..a..', '.bbb.', '.cdcb', '.bcb.'],
    ['..a..', '.ab..', '.bcb.', '.cdc.', '.bcb.'],
    ['.....', '.a...', '.bb..', 'bcdc.', '.bcb.'],
]
FIRE = {'a': (226, 112, 44), 'b': (246, 160, 62), 'c': (255, 214, 120), 'd': (255, 246, 210)}


def under(raw, left, right):
    """The planks' ends, the beam and the legs between two columns, the legs down to the foot."""
    return cut(raw, left, WALK, right, WALK + UNDER)


def standing(raw, box, plain=None):
    """What stands on the deck in a box of the painting, the deck's top taken off from under it."""
    left, top, right = box
    piece = cut(raw, left, top, right, WALK)
    if plain is not None:
        piece[:, plain] = 0

    return piece


def rope_post(raw, left, right):
    """A stage's post with its lashings, pulley and hanging rope, its shaft shortened."""
    tall = cut(raw, left, 20, right, WALK)

    return np.concatenate([tall[: SHAFT[0] - 20], tall[SHAFT[1] - 20 :]])


def foot_of(canvas, piece, x, walk):
    lay(canvas, piece, x, walk - piece.shape[0])


def ends(canvas, walk, columns):
    """The planks and the beam end on an inked edge, not on the cut of the picture."""
    for x in columns:
        solid = canvas[walk : walk + 10, x, 3] > 0
        canvas[walk : walk + 10, x][solid] = (*INK, 255)


def wood(pixels):
    """Wet silver-brown timber out of the painting's green."""
    return graded(pixels, (1.1, 1.03, 0.96), 0.8, 4)


def bracket(canvas, left, right, row):
    """The bamboo arm a lamp hangs from."""
    for i, tone in enumerate((POLE[0], POLE[1], INK)):
        bar(canvas, (left, row + i, right, row + i + 1), tone)

    dot(canvas, left, row, INK)
    dot(canvas, left, row + 1, INK)


# the near stage: 109 wide, the ferry moored at its right end; the wheel of its rope round (99, 19)
NEAR_LAMP = (78, 33)


def near_stage():
    raw = own('canal-banks')
    canvas = blank(109, ABOVE + UNDER)
    lay(canvas, under(raw, 151, 205), 0, ABOVE)
    lay(canvas, under(raw, 32, 87), 54, ABOVE)
    ends(canvas, ABOVE, (0,))

    post = rope_post(raw, 64, 83)
    capped(post, (3, 9))
    post[-5:, 17:] = 0
    foot_of(canvas, post, 86, ABOVE)
    canvas[ABOVE, 108] = 0

    sacks = standing(raw, (46, 86, 65))
    sacks[:8, :3] = 0
    sacks[:2] = 0
    foot_of(canvas, sacks, 64, ABOVE)

    top = ABOVE - 45
    bracket(canvas, 74, 87, top - 3)
    lay(canvas, cut(raw, 53, 66, 63, 85), 73, top)

    canvas = few(lamplit(wood(canvas), NEAR_LAMP, 44, 0.42), 28)
    bar(canvas, (75, 31, 81, 36), GLASS[1])
    burn(canvas, (76, 32))

    return canvas


# the far stage: 128 wide, the ferry's end at its left edge; the wheel of its rope round (6, 19)
FAR_LAMP = (90, ABOVE - 21)


def thatch(raw):
    """The roof seen flat, its ragged right end turned over for the left, where the painting shows
    the roof's inside."""
    roof = cut(raw, 207, 38, 261, 69)

    return side_by_side(roof[:, -11:][:, ::-1], roof)


def hut(raw):
    """The landing's shelter: its posts, the basket the lamp stands on, the water jars, the thatch."""
    canvas = blank(66, WALK - 38)
    inside = cut(raw, 202, 66, 256, WALK)
    inside[:, :5][inside[:, :5, 0] > 60] = 0
    inside[24:, :9] = 0
    inside[24:, 4:9][:] = inside[20:21, 4:9]
    inside[12:19, 17:24] = 0
    inside[:, 51:] = 0
    lay(canvas, inside, 9, 66 - 38)
    lay(canvas, thatch(raw), 0, 0)

    return canvas


def capped(post, columns):
    """The post's top on a whole inked line."""
    top = np.nonzero(post[:, columns[0] : columns[1], 3].all(1))[0][0]
    post[:top] = 0
    bar(post, (columns[0], top, columns[1], top + 1), INK)


def flame(canvas, foot, frame):
    x, y = foot
    rows = FLAMES[frame]
    for row, tones in enumerate(rows):
        for column, tone in enumerate(tones):
            if tone != '.':
                dot(canvas, x + column - 2, y - len(rows) + 1 + row, FIRE[tone])


def far_stage(frame=0):
    raw = own('canal-banks')
    canvas = blank(128, ABOVE + UNDER)
    lay(canvas, under(raw, 132, 260), 0, ABOVE)
    ends(canvas, ABOVE, (0,))

    post = rope_post(raw, 134, 152)
    capped(post, (10, 16))
    foot_of(canvas, post, 2, ABOVE)
    foot_of(canvas, standing(raw, (183, 91, 189)), 51, ABOVE)
    foot_of(canvas, hut(raw), 61, ABOVE)

    jars = canvas[:ABOVE, 96:117].copy()
    canvas = wood(canvas)
    clay = is_near(jars, (120, 72, 52), 150) & (jars[..., 0] > jars[..., 1] + 18)
    canvas[:ABOVE, 96:117][clay] = graded(jars, (1.12, 1.0, 0.95), 1.1)[clay]
    canvas = few(lamplit(canvas, FAR_LAMP, 40, 0.45), 32)
    flame(canvas, (FAR_LAMP[0], FAR_LAMP[1] + 4), frame)

    return canvas
