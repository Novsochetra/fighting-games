"""The raiders' timber in the rubble field, after field-timber.png: the derrick's mast and jib, made as
tall as its pulley hangs, the block it swings in its sling, the plank shelf on its ropes and the cart."""
from bm_props_bits import beam
from bm_props_matter import blank, lay, put
from bm_props_parts import mossed, patched, petals
from bm_props_shapes import crack, disc, stone
from bm_props_wood import board, upright
from bm_sets_cut import LINE, columns, cut, lined, matter
from bm_sets_parts import lashing, pulley

NAMES = 'new_timber rope'
# the mast's foot is on the last row; the rope leaves the pulley at PULLEY, 140 rows over that foot
DERRICK, MAST, PULLEY = (70, 164), 18, (54, 23)


def lines_of(out):
    """The dark edge a drawing by hand gives its parts, in the zone's own outline."""
    out.light[out.light <= 0.01] = LINE

    return out


def mast(tall):
    out = put(blank(11, tall), upright(board, 9, tall, 12, base=0.54, streak=0.24), 'new_timber', 1, 0)
    lay(out, matter(cut('field-timber', (28, 11, 37, 17)), NAMES), 1, 0)
    wraps = matter(cut('field-timber', (27, 18, 38, 25)), NAMES)
    for y in (9, 50, tall - 34):
        lay(out, wraps, 0, y)

    return out


def footing():
    """The mast's bed: the painting's five squared stones."""
    return patched(matter(cut('field-timber', (16, 48, 51, 68)), 'stone'), 5, 4)


def derrick():
    out = blank(*DERRICK)
    beam(out, (MAST + 2, 70), (MAST + 26, 28), 6, 'new_timber', 4, base=0.46)
    beam(out, (MAST, 38), (MAST + 45, 6), 9, 'new_timber', 7, base=0.58, streak=0.2)
    lines_of(out)
    lay(out, mast(DERRICK[1] - 18), MAST - 5, 0)
    lay(out, footing(), 0, DERRICK[1] - 20)
    lay(out, pulley(), PULLEY[0] - 8, PULLEY[1] - 15)

    return lined(out)


BLOCK = (28, 26)


def block():
    """Squared, a band of lotus petals under its lip, in a rope sling knotted on the jib's rope."""
    wide, tall = BLOCK
    face = crack(stone(wide, tall, 14, base=0.64, wear=2), (12, 14), 10, 4)
    out = put(blank(wide + 4, tall + 18), face, 'odd_stone', 2, 18)
    lay(out, petals(14, 5, 'odd_stone'), 9, 20)
    patched(mossed(out, 3, 0.4, 2), 8, 2)
    lines_of(out)
    for x in (5, 22):
        lay(out, lashing(tall + 1), x, 17)

    sling(out, wide + 4)

    return out


def sling(out, wide):
    middle = wide // 2
    for y in range(4, 18):
        spread = round((y - 4) * 0.6)
        for side in (-1, 1):
            x = middle + side * spread
            for step, tone in ((-1, LINE), (0, 0.95 if y % 3 else 0.5), (1, 0.62 if y % 3 else 0.3), (2, LINE)):
                if out.light[y, x + step] != out.light[y, x + step] or tone > 0:
                    out.light[y, x + step], out.ink[y, x + step] = tone, 'rope'

    knot = matter(cut('field-timber', (83, 32, 90, 39)), 'rope')
    lay(out, knot, middle - 3, 1)

    return out


SHELF, SHELF_ROPES = 48, 104


def shelf():
    """A plank on two ropes that go up out of the screen."""
    plank = matter(cut('field-timber', (23, 96, 70, 103)), NAMES)
    whole = columns(plank, ((0, 20), (19, 47)))
    out = blank(SHELF, SHELF_ROPES + 9)
    for x in (3, SHELF - 9):
        for y in range(0, SHELF_ROPES, 24):
            lay(out, lashing(24), x, y)

    lay(out, whole, 0, SHELF_ROPES)

    return out


def wheel(across, seed):
    """A solid wheel sawn from boards, an iron pin through its hub."""
    out = put(blank(across, across), disc(across, seed, base=0.56), 'new_timber')
    for x in (across // 3, across - across // 3 - 1):
        inside = out.light[2:-2, x] > 0
        out.light[2:-2, x][inside] = 0.2

    put(out, disc(6, seed, base=0.72), 'iron', across // 2 - 3, across // 2 - 3)

    return out


def cart():
    """A flat bed on two solid wheels, two squared stones roped on it, high enough to crouch behind."""
    out = blank(54, 42)
    put(out, stone(26, 22, 21, base=0.62), 'odd_stone', 2, 2)
    lay(out, petals(26, 6, 'odd_stone'), 2, 4)
    put(out, crack(stone(21, 16, 9, base=0.62), (13, 2), 9, 3), 'stone', 27, 8)
    patched(mossed(out, 4, 0.5, 2), 6, 2)
    put(out, board(8, 5, 2, base=0.5), 'new_timber', 46, 25)
    put(out, board(48, 7, 5, base=0.62), 'new_timber', 0, 23)
    for x in (4, 28):
        lay(out, wheel(16, x), x, 26)

    lines_of(out)
    for x, top in ((13, 1), (36, 7)):
        lay(out, lashing(27 - top), x, top)

    return out
