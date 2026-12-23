"""Lamps, and the gong that says a ride is ready. A lit lamp is four frames of one flame; `spots` says
where its light sits in the picture. What stands close to a flame is painted in the lamp's own amber."""
import numpy as np

from bm_props_bits import cord
from bm_props_hides import rubble
from bm_props_matter import blank, drawn, lay, put
from bm_props_parts import knot, shaded
from bm_props_shapes import disc, stone, turned
from bm_props_wood import bamboo, board, twist, upright
from bm_props_worn import chipped, overgrown, shouldered, stained, sunlit

FLAMES = (
    ('..3..', '..4..', '.354.', '.465.', '34653', '35653', '.343.'),
    ('.3...', '..3..', '.44..', '.465.', '34653', '35653', '.343.'),
    ('..3..', '..3..', '..5..', '.455.', '34663', '35653', '.343.'),
    ('...3.', '..3..', '..54.', '.564.', '34653', '35653', '.343.'),
)
WICKS = (('.3.', '.4.', '354', '465', '.5.'), ('3..', '.4.', '454', '465', '.5.'), ('.4.', '.5.', '455', '365', '.5.'),
         ('..3', '.4.', '454', '564', '.5.'))
# how a lamp burns while her light is near: low, and pale jade
LOW = (('.....', '.....', '.....', '..4..', '.355.', '.464.', '..3..'), ('.....', '.....', '.....', '...3.', '.445.', '.463.', '..3..'))
BOWL = ('kk........k..', 'khkkkkkkkkhkk', 'khhhoommmddkd', '.khhoommmdk.k', '..khommmdkkk.', '...kkmmkk....', '....kddk.....', '...khmmdk....',
        '...kkkkkk....')
BOWL_INKS = dict(k=('clay', 0.05), h=('clay', 0.98), o=('clay', 0.76), m=('clay', 0.56), d=('clay', 0.34))


def flame(rows, ink='flame'):
    return drawn(rows, {str(step): (ink, step / 6) for step in range(7)})


def warmed(out, spot, reach):
    """What a flame lights: all of the stone, wood and cane right under it goes to amber; further off only
    what faces it does, so no brown speck is left in the shade."""
    y, x = np.mgrid[0:out.height, 0:out.width]
    far = np.hypot(x - spot[0], (y - spot[1]) * 0.9) / reach
    mine = np.isin(out.ink, ('stone', 'odd_stone', 'bamboo', 'new_timber', 'rope', 'moss')) & (out.light > 0.1)
    mine &= (far < 0.62) | ((far < 1) & (out.light > 0.52 + (far - 0.62) * 0.6))
    out.ink[mine] = 'lamplit'
    out.light[mine] = np.clip(out.light[mine] + 0.08, 0.3, 1)

    return out


def lit(base, spots, reach=9, flames=FLAMES, ink='flame'):
    """The lamp `base` burning, a frame for each of `flames`. A spot is the middle of a flame's foot."""
    frames = []
    for i in range(len(flames)):
        out = lay(blank(base.width, base.height), base)
        for j, (x, y) in enumerate(spots):
            if ink == 'flame':
                warmed(out, (x, y), reach)

            shape = flame(flames[(i + j) % len(flames)], ink)
            lay(out, shape, x - shape.width // 2, y - shape.height + 1)

        frames.append(out)

    return frames


def pole_lamp():
    """A clay bowl on a cane as tall as a door, three stones round its foot."""
    out = blank(18, 54)
    put(out, upright(bamboo, 5, 38, 3, base=0.6), 'bamboo', 6, 15)
    lay(out, drawn(BOWL, BOWL_INKS), 3, 7)
    knot(out, 6, 18)

    return sunlit(rubble(out, [(4, 45, 9, 7), (0, 48, 8, 6), (9, 47, 9, 7)], 5, odd=(1,)), 3)


def hanging_lamp(rope=20):
    """The same bowl on three cords under a rope."""
    out = blank(15, rope + 19)
    put(out, twist(rope, 2).T, 'rope', 7, 0)
    knot(out, 5, rope - 4)
    for x in (2, 12):
        cord(out, (7, rope), (x, rope + 12))

    lay(out, drawn(BOWL[:7], BOWL_INKS), 1, rope + 11)

    return out


def shelf_lamp():
    """A bowl on a board, on a stone let into the wall."""
    out = blank(18, 26)
    for x, y, wide in ((6, 22, 6), (3, 19, 12)):
        put(out, stone(wide, 4, x, base=0.5, wear=0), 'stone', x, y)

    put(shaded(out, (3, 19, 15, 21), 0.16), board(18, 5, 4, base=0.64), 'new_timber', 0, 15)

    return lay(out, drawn(BOWL[:6], BOWL_INKS), 3, 9)


def floor_lamp():
    """Set in from the picture's left edge: the flame at its lip is wider than the lip."""
    return lay(blank(15, 16), drawn(BOWL, BOWL_INKS), 2, 7)


def court_lamp():
    """A stone lamp of the court: petals under its bowl, a stem, a square foot."""
    out = blank(20, 38)
    put(out, stone(18, 7, 4, base=0.52, wear=0), 'stone', 1, 31)
    stem = turned([5, 4, 3.4, 3.4, 4, 4.6, 4, 3.4, 3.4, 3.4, 4, 5, 6], 6, base=0.54)
    put(out, stem, 'stone', 4, 19)
    bowl = turned([9, 9.6, 9.4, 8.4, 6.6, 5], 7, base=0.6)
    put(out, bowl, 'stone', 0, 14)
    out.light[15, 2:18] = 0.2
    chipped(out, (18, 31, 3), (1, 37, 2), seed=4)

    return overgrown(sunlit(out, 5, 0.5), (4, 33), (4, 3), 6)


def cluster():
    """Three clay lamps on a broken block."""
    out = blank(30, 26)
    put(out, stone(28, 11, 8, base=0.52), 'stone', 1, 15)
    chipped(out, (28, 15, 4), (1, 25, 3), seed=6)
    shouldered(sunlit(stained(out, 7, 16, 8, 4), 4, 0.5), 20, 7, 3, deep=2, tufts=False)
    for x, y in ((1, 9), (16, 9), (8, 11)):
        lay(out, drawn(BOWL[:6], BOWL_INKS), x, y)

    return out


def gong(swing=0):
    """A bronze gong in a cane frame: at rest, or `swing` rows aside when it is struck."""
    out = blank(30, 32)
    face = disc(19, 5, base=0.56)
    y, x = np.mgrid[0:19, 0:19]
    far = np.hypot(x - 9, y - 9)
    face = np.where(np.abs(far - 6.3) < 0.6, face - 0.22, face)
    face = np.where(far < 3, 0.8 - (x - 9) * 0.07 - (y - 9) * 0.07, face)
    for hang in (9, 20):
        cord(out, (hang, 4), (hang + swing, 10))

    put(out, face, 'bronze', 6 + swing, 8)
    for left in (1, 25):
        put(out, upright(bamboo, 5, 30, left + 2, base=0.6 - left * 0.004), 'bamboo', left, 2)

    put(out, bamboo(30, 5, 9, base=0.66), 'bamboo', 0, 1)
    for x in (1, 25):
        knot(out, x, 0)

    return out
