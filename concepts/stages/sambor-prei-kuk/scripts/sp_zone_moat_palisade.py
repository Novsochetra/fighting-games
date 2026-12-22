"""The raiders' palisade across the marsh's boardwalk, drawn pole by pole in the greys of their trestle and the
ochre of their lookout: sharpened timber and bamboo between two stout posts, two rails lashed over
them. `sp_breakables.py` packs its three frames: shut, struck, broken down.
"""
import numpy as np
from PIL import Image

from sp_zone_moat_lib import rgb

WIDE, TALL, FOOT = 63, 58, 56
OUTLINE = '#1c3038'
# two steps darker and cooler than a khaki coat, so a raider before it stands out; only the left rims are light
TIMBER = ['#24363f', '#30434b', '#41524f', '#525c57', '#8f8872', '#c8b692']
BAMBOO = ['#293b3e', '#38473f', '#4c5243', '#646447', '#a29362', '#d8c48c']
ROPE = ['#5a4630', '#a88a56', '#dcc48c']
# each pole between the posts: (its middle, how tall, how wide, bamboo, how far its top leans)
POLES = [
    (11, 43, 4, False, 0), (15, 47, 3, True, 1), (19, 41, 5, False, 0), (24, 46, 3, True, -1), (28, 44, 4, False, 0),
    (32, 40, 4, False, 1), (36, 48, 3, True, 0), (40, 43, 5, False, -1), (45, 46, 3, True, 1), (49, 41, 4, False, 0),
]
POSTS = [(5, 55, 7), (56, 52, 7)]
RAILS = [16, 34]


def put(canvas, x, y, tone):
    if 0 <= x < WIDE and 0 <= y < TALL:
        canvas[y, x] = (*rgb(tone), 255)


def layer():
    return np.zeros((TALL, WIDE, 4))


def over(canvas, piece):
    solid = piece[..., 3] > 0
    canvas[solid] = piece[solid]


def outlined(piece):
    """a dark teal line round it, where nothing of its own is"""
    solid = piece[..., 3] > 0
    grown = np.zeros_like(solid)
    grown[1:] |= solid[:-1]
    grown[:-1] |= solid[1:]
    grown[:, 1:] |= solid[:, :-1]
    grown[:, :-1] |= solid[:, 1:]
    piece[grown & ~solid] = (*rgb(OUTLINE), 255)

    return piece


def furrows(wide, tall, seed):
    """how much each pixel of a pole's bark is off its round shade: long streaks, a knot here and there"""
    rng = np.random.default_rng(seed)
    out = np.zeros((tall, wide), int)
    for i in range(wide):
        y = int(rng.integers(0, 6))
        while y < tall:
            long = int(rng.integers(3, 11))
            out[y:y + long, i] = int(rng.choice([-1, -1, 0, 1]))
            y += long + int(rng.integers(2, 9))

    return out


def pole(canvas, spot, tall, wide, *, bamboo=False, lean=0, snapped=False):
    """round in the sun of the upper left; sharpened to a pale point, or snapped into splinters"""
    ramp = BAMBOO if bamboo else TIMBER
    left, top = spot - wide // 2, FOOT - tall
    bark = furrows(wide, tall, spot * 7 + tall)
    piece = layer()
    for y in range(top, FOOT):
        down = y - top
        shift = round(lean * (FOOT - y) / tall)
        ring = (y + spot * 3) % 10 if bamboo else 9
        for i in range(wide):
            if down < (i * 5 + spot) % 4 if snapped else abs(i - (wide - 1) / 2) > down * 0.42 + 0.3:
                continue

            round_tone = 4 if i == 0 else 3.1 - 2.6 * i / max(1, wide - 1) - (down > tall * 0.7) * 0.5
            hewn = down < (3 if snapped else wide + 1)
            step = 5 - i // 2 if ring == 0 else round_tone + hewn - (ring == 1) + (0 if bamboo or hewn else bark[down, i])
            put(piece, left + shift + i, y, ramp[int(np.clip(round(step), 0, 5))])

    over(canvas, outlined(piece))


def rail(canvas, row, span, drop=0):
    """a bamboo laid across, pale along its top; `drop` rows lower at its right end"""
    left, right = span
    piece = layer()
    for x in range(left, right):
        y = row + round(drop * (x - left) / max(1, right - left))
        ring = (x + row) % 13
        # the sun runs along its upper edge between the poles' shades, and no further down
        for dy, step in enumerate((4 if ring not in (6, 7) else 3, 3, 1)):
            put(piece, x, y + dy, BAMBOO[min(5, step + (ring == 0) - (ring == 1))])

    over(canvas, outlined(piece))


def lashing(canvas, x, row):
    """three turns of rope crossed over a rail, an end hanging"""
    for i in range(6):
        put(canvas, x - 2 + i, row - 1 + i, ROPE[1])
        put(canvas, x - 1 + i, row - 1 + i, ROPE[2])
        put(canvas, x + 3 - i, row - 1 + i, ROPE[1])

    put(canvas, x + 1, row + 1, ROPE[0])
    put(canvas, x, row + 5, ROPE[1])
    put(canvas, x, row + 6, ROPE[0])


def wedges(canvas, spots):
    """bricks knocked in at the posts' feet, straw round them"""
    for x, y, long in spots:
        for i in range(long):
            for dy, tone in enumerate(('#b86a48', '#8a4636', '#5c302f')):
                put(canvas, x + i, y + dy, tone if i < long - 1 else '#4a2c30')


def straw(canvas, spots):
    for x, tall in spots:
        for i in range(tall):
            put(canvas, x + i // 3, FOOT - i, ['#68683e', '#9c9652', '#dfd39d'][min(2, i // 2)])


def posts(canvas):
    for x, tall, wide in POSTS:
        pole(canvas, x, tall, wide)


def shut():
    canvas = np.zeros((TALL, WIDE, 4))
    for x, tall, wide, bamboo, lean in POLES:
        pole(canvas, x, tall, wide, bamboo=bamboo, lean=lean)

    for row in RAILS:
        rail(canvas, FOOT - 44 + row, (2, 60), drop=1 if row == RAILS[0] else -1)

    posts(canvas)

    return finished_with(canvas, [(x, FOOT - 44 + row) for row in RAILS for x in (5, 24, 40, 55)])


def finished_with(canvas, ties):
    for x, row in ties:
        lashing(canvas, x, row)

    wedges(canvas, [(0, 54, 6), (7, 55, 5), (52, 55, 6), (57, 53, 6)])
    straw(canvas, [(13, 6), (15, 4), (35, 5), (47, 6), (49, 4), (62, 5)])

    return Image.fromarray(canvas.astype(np.uint8), 'RGBA')


def struck():
    """its right half stove in: poles snapped at odd heights, the rails broken and hanging"""
    canvas = np.zeros((TALL, WIDE, 4))
    for i, (x, tall, wide, bamboo, lean) in enumerate(POLES):
        if i < 5:
            pole(canvas, x, tall - (i % 2) * 2, wide, bamboo=bamboo, lean=lean - (i > 2) * 3)
        else:
            pole(canvas, x, [20, 13, 27, 9, 18][i - 5], wide, bamboo=bamboo, lean=[3, 2, 4, 1, 2][i - 5], snapped=True)

    rail(canvas, FOOT - 44 + RAILS[0], (2, 33), drop=4)
    rail(canvas, FOOT - 44 + RAILS[1], (2, 60), drop=5)
    posts(canvas)

    return finished_with(canvas, [(5, 28), (24, 30), (5, 46), (24, 48), (55, 50)])


def down():
    """the two posts, stubs between them, the rest trodden flat"""
    canvas = np.zeros((TALL, WIDE, 4))
    for i, (x, _, wide, bamboo, _) in enumerate(POLES):
        pole(canvas, x, [12, 5, 9, 3, 6, 4, 8, 3, 11, 6][i], wide, bamboo=bamboo, lean=[-1, 1, 2, 0, -2, 1, 2, 0, 1, 1][i], snapped=True)

    rail(canvas, 51, (14, 47), drop=3)
    rail(canvas, 53, (20, 52), drop=-2)
    posts(canvas)

    return finished_with(canvas, [(5, 28), (55, 30), (5, 46)])


def frames():
    return [shut(), struck(), down()]
