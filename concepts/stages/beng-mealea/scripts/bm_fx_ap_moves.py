"""What the Ap does with her light: the level streak of her swoop, the ring that gathers on the floor
as she kindles and the column that lifts a stone. A wisp of hers gone off is in bm_fx_ap_burst.py."""
import numpy as np
from scipy.ndimage import rotate

from bm_fx_her import STEPS
from bm_fx_strokes import stroke, tapered
from bm_fx_tools import lit_by, loop_of, rough

STREAK = (156, 23)
# aqua like all that shines round her in her court: the green of her light, added onto its stones, is emerald
STREAKED = np.array([(0, 0, 0), (6, 20, 25), (14, 42, 50), (30, 74, 84), (66, 118, 122), (116, 160, 154), (232, 250, 240)])
# and jade once she is half beaten, as the light round her is then (AP_COLORS.turned)
TURNED = np.array([(0, 0, 0), (5, 21, 19), (13, 45, 41), (30, 82, 74), (66, 128, 114), (118, 168, 150), (232, 250, 240)])
LASH = (40, 52)
# how many degrees down it points in each of its pictures: she falls steeply and skims out level
FALLS = {'ap-streak': 0, 'ap-streak-25': 25, 'ap-streak-45': 45}
# how wide each ring is as it draws in, and how bright
RINGS = ((104, 0.62), (84, 0.72), (62, 0.84), (40, 0.94), (24, 1))
COLUMN = (38, 116)
# each strand of the column: (how often it swings over the height, where it starts, how wide, how high it
# gets, half its width, how bright). No two swing alike, so they cross at heights of their own
STRANDS = ((1.15, 0.2, 8.5, 1.0, 1.15, 0.7), (1.7, 2.4, 7, 0.86, 0.95, 0.68), (0.85, 3.9, 10, 0.93, 0.8, 0.62),
           (2.2, 5.1, 5.5, 0.72, 0.7, 0.6), (1.4, 1.5, 11, 0.62, 0.6, 0.52))


def streak():
    """How bright her swoop is, going right: a head drawn out to a point and a long torn tail behind it."""
    width, height = STREAK
    along = np.arange(width) / (width - 1)
    rows = np.arange(height)[:, None] - (height - 1) / 2
    # swelling slowly over the whole of its length, then gone to a point in its last fifth
    half = np.where(along < 0.8, 0.8 + 8.4 * (along / 0.8) ** 1.8, 9.2 * np.clip((0.985 - along) / 0.185, 0, 1) ** 0.62)
    torn = rough(width, height, (26, 2.4), 7) * (1 - along) ** 0.7
    middle = 0.9 * np.sin(along * 13) * (1 - along)
    body = np.clip(1 - np.abs(rows - middle) / (half + 0.4), 0, 1) ** 0.6 * (half > 0.05)
    loose = 0
    for row, start, long in ((-7, 0.3, 0.3), (6, 0.18, 0.34), (-4, 0.05, 0.3), (8, 0.5, 0.2)):
        x = np.linspace(start, start + long, 70) * width
        loose = np.maximum(loose, stroke(STREAK, x, (height - 1) / 2 + row * tapered(70, 0.9, 0.95) ** 0.3, 0.5, 0.42 * tapered(70)))

    white = (np.abs(rows - middle) < 0.8) & (along > 0.86)
    cover = np.maximum(np.clip(body + 0.75 * torn * (body > 0), 0, 1) * np.clip(0.12 + along, 0, 1) ** 0.8, loose)

    return np.where(white, cover, np.minimum(cover, 5 / 6))


def falling(degrees):
    """The streak along a way down, turned before it is drawn in steps, so its pixels lie square."""
    return rotate(streak(), -degrees, order=1) if degrees else streak()


def crescent():
    """The edge of the blow her hair strikes, going right: an arc round the tips of it, broad and bright at its front, its
    two horns drawn back over and under them."""
    width, height = LASH
    along, turn = np.linspace(-1, 1, 160), 1.25
    x = 5 + (width - 13) * np.cos(along * turn) ** 0.9
    y = (height - 1) / 2 + (height / 2 - 2.5) * np.sin(along * turn) / np.sin(turn)
    left = 1 - np.abs(along)
    front = stroke(LASH, x, y, 0.4 + 3.4 * left ** 1.2, np.clip(0.3 + 0.75 * left, 0, 5 / 6))
    after = stroke(LASH, x - 6.5, (height - 1) / 2 + (y - (height - 1) / 2) * 0.8, 0.3 + 1.1 * left, 0.42 * left)

    return np.maximum(front, after)


def ring(width, bright):
    """A ring of light on the floor, seen edge on: only its near side, a shallow arc, and low tongues of
    light that stand up off it and all bend in to its middle. Its two ends lie on the floor's top row,
    `LINE` rows down."""
    size, depth = (width, 13), 2.7
    across = np.linspace(-1, 1, width * 2)
    x = (width - 1) / 2 + across * (width / 2 - 1.5)
    arc = LINE + depth * np.sqrt(np.clip(1 - across ** 2, 0, 1))
    uneven = 0.75 + 0.25 * np.sin(across * 9 + width)
    cover = stroke(size, x, arc, 0.8, bright * uneven)

    count = max(4, width // 7)
    for i in range(count):
        place = -0.95 + 1.9 * (i + 0.5 + 0.22 * np.sin(i * 2.4)) / count
        tall = (2.4 + 4.6 * abs(np.sin(i * 1.9 + width))) * (0.7 + 0.3 * (1 - abs(place)))
        rise = np.linspace(0, 1, 16)
        foot = LINE + depth * np.sqrt(1 - place ** 2)
        lean = -np.sign(place) * (0.4 + 0.42 * tall) * rise ** 1.8
        column = (width - 1) / 2 + place * (width / 2 - 2) + lean
        tongue = stroke(size, column, foot - 0.7 - tall * rise, 1.6 * (1 - rise) ** 0.8, bright * (0.95 - 0.55 * rise))
        cover = np.maximum(cover, tongue)

    return lit_by(cover, STEPS, seam=3)


LINE = 8


def rising(phase, strand):
    """One strand of the column from the floor up: it leans out along the floor at its foot, winds upward
    and leaves the others near its end, where it goes out."""
    swings, start, wide, top, half, bright = strand
    width, height = COLUMN
    up = np.linspace(0, 1, 170)
    row = height - 3 - up * (height - 5) * top
    winds = np.sin(up * top * swings * 2 * np.pi + start - 0.45 * np.sin(phase + start))
    reach = wide * (0.62 + 0.38 * np.sin(up * 5 + start + phase))
    foot = np.sin(start * 1.9) * 17 * np.clip(1 - up * 11, 0, 1) ** 1.6
    middle = np.clip((width - 1) / 2 + reach * winds * np.clip(up * 7, 0, 1) + foot, 1.5, width - 2.5)
    # its light climbs it in waves
    waves = 0.8 + 0.2 * np.sin(up * 21 - phase + start)
    gone = np.clip((1 - up) * 2.6, 0, 1) ** 0.8

    return stroke(COLUMN, middle, row, half * (0.35 + 0.65 * gone) * waves, bright * waves * gone * np.clip(0.4 + up * 9, 0, 1))


def column(phase):
    """What lifts a stone: loose strands that wind up round each other and go out one by one, the light they
    leave on the floor, and sparks that climb out of it. Its top never closes, or it would be a fish."""
    width, height = COLUMN
    x, y = np.arange(width)[None] - (width - 1) / 2, np.arange(height)[:, None]
    up = 1 - y / height
    drifts = np.roll(rough(width, height, (13, 17), 3), -round(phase / (2 * np.pi) * height), axis=0)
    air = 0.3 * np.clip(1.15 - np.abs(x + 2 * np.sin(up * 7 + phase)) / 12 + 0.3 * drifts, 0, 1) ** 1.3 * np.clip(1.1 - up * 1.4, 0, 1)
    near = np.clip(1 - np.abs(x) / 18, 0, 1)
    flare = 0.6 * near ** 0.7 * np.clip(1 - np.abs(y - (height - 3)) / (1.2 + 2.6 * near), 0, 1)
    cover = np.maximum.reduce([air, flare, *(rising(phase, strand) for strand in STRANDS)])
    for i in range(7):
        climbed = (phase / (2 * np.pi) + i * 0.37) % 1
        row, column_ = round(height * (0.62 - 0.09 * i + 0.1 * (i % 3) - 0.2 * climbed)), round(width / 2 + 12 * np.sin(i * 2.3))
        cover[max(row, 1):max(row, 1) + 2, column_] = 0.66 * (1 - 0.6 * climbed)

    return lit_by(cover, STEPS, seam=2)


def pictures():
    covers = {**{name: falling(degrees) for name, degrees in FALLS.items()}, 'ap-lash': crescent()}

    return {
        **{f'{name}{end}': lit_by(np.clip(cover, 0, 1), colours, seam=2) for name, cover in covers.items()
           for end, colours in (('', STREAKED), ('-turned', TURNED))},
        'ap-ring': [ring(*size) for size in RINGS],
        'ap-column': loop_of(4, column),
    }
