"""The raiders' own things in the Carved Gallery (`zg-`), from the lead's picture of a mason's yard,
brought to the size of a man of 30 px and dulled, so that the coals are the only thing that burns.
"""
from bc_art import boxed, graded
from bc_ec_common import moving, stillness
from bc_ec_lib import Brush, blank, flame, given, put

DULL = (0.86, 0.9, 0.92)
# the yard's picture at a man's size, and the few things that are bigger beside him
YARD, BENCH = 226, 256


def thing(name, width, across, low=False):
    """The piece whose middle lies `across` of the way over a picture, in its upper or lower row."""
    whole = given(name, width)
    row = [(box, piece) for box, piece in boxed(whole) if (box[1] > whole.height * 0.45) == low]

    return min(row, key=lambda one: abs((one[0][0] + one[0][2]) / 2 - across * whole.width))[1]


def dulled(piece, saturation=0.62):
    return graded(piece, DULL, saturation)


def glowing(brazier):
    """Its coals breathe: a dark crust with cracks of fire that change places over the loop."""
    frames = []
    for frame in range(4):
        fire = Brush(brazier.width, brazier.height, 'flame', 5)
        middle = brazier.width // 2
        for i, high in enumerate((1, 2, 3, 4, 4, 3, 4, 3, 2, 1)):
            x = middle - 10 + i * 2
            for step in range(high):
                heat = (i * 3 + step * 5 + frame * 2) % 7
                fire.rect(x, 7 - step, x + 1, 7 - step, 0 if heat < 2 else 2 if heat < 4 else 3 if heat < 6 else 5)

        frames.append(burning(put(brazier.copy(), fire.image, 0, 0), frame))

    return frames


def burning(coals, frame):
    """Three low flames over them, each at its own beat."""
    canvas = blank(coals.width, coals.height + 5)
    put(canvas, coals, 0, 5)
    for i, x in enumerate((8, 13, 17)):
        put(canvas, flame(frame + i), x - 2, 3 - (i == 1) * 2)

    return canvas


def rollers(log):
    """Three logs to move a slab on: two side by side, one on top."""
    canvas = blank(log.width + 9, log.height * 2 - 1)
    put(canvas, log, 0, log.height - 1)
    put(canvas, log, 9, log.height - 1)
    put(canvas, log, 5, 0)

    return canvas


def mason_pieces():
    log = thing('mason-things', YARD, 0.41, low=True)
    coals = thing('mason-things', BENCH, 0.58, low=True)
    upper = {name: thing('mason-things', YARD, across)
             for name, across in (('mallet', 0.06), ('rope', 0.24), ('jar', 0.75))}
    lower = {name: thing('mason-things', size, across, low=True)
             for name, size, across in (('bench', BENCH, 0.23), ('tea', YARD, 0.76))}

    return {
        **{f'zg-{name}': stillness(dulled(piece)) for name, piece in (upper | lower).items()},
        'zg-rollers': stillness(dulled(rollers(log.crop((0, 0, log.width, 7))))),
        'zg-coals': moving(glowing(dulled(coals)), 11, lit=[[coals.width // 2, 7]]),
    }
