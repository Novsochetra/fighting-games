"""Whole stones over the level joints of the way down, so that none goes from one side of the screen to the other: the one under the
last course of the Outer Wall's kit and the one under the course below it (`ROOF`), and the one where the plain wall ends and
`gal-fall` begins (`FOOT`). What reaches up over the kit's own foot is a picture of its own, `wall/fall-across`, as the game draws
that kit over the way down (`strip-seam.js`)."""
import numpy as np

from pk_hall_painted_fall_lay import JOINT, bare, lay, lifted, single
from pk_hall_painted_fall_light import in_the_light
from pk_hall_painted_fall_stones import LIGHT, STONE

WIDTH = 384
# of each place: the rows, in which no two stones have the same number; how dark a joint is there; the numbers of which no pixel
# stays; those that are whole again as they are painted, with their new first row; and the whole stones of the plain wall that
# lie there instead: (number, kind, lightness, column, row, columns wider, rows higher), and the number of the first of them
ROOF = {
    'rows': (40, 140), 'joint': 0.7, 'gone': (18, 20, 21, 23, 25, 27, 28, 29), 'whole': (), 'first': 800,
    'stones': ((2, 'rust', 22, 91, 51, 4), (5, 'umber', 22, 224, 51, -2), (72, 'rust', 21, 50, 63, 4, -2), (12, 'wine', 22, 135, 62, 2),
               (18, 'umber', 22, 193, 63, 6), (-82, 'rust', 23, 254, 62), (65, 'brown', 23, 271, 80), (-8, 'brown', 24, 86, 76, -3),
               (17, 'umber', 23, 84, 97, -7), (27, 'umber', 24, 41, 92, -12), (6, 'rust', 24, 226, 81, -12)),
}
FOOT = {
    'rows': (430, 550), 'joint': 1, 'gone': (13, 14, 18, 26, 31, 32, 35, 39, 109, 111, 112, 114, 115, 116, 500),
    'whole': ((15, 489), (21, 489)), 'first': 700,
    'stones': ((-58, 'brown', 29, 16, 467), (-82, 'rust', 28, 66, 472), (-72, 'umber', 30, 99, 474), (36, 'umber', 28, 20, 493),
               (26, 'umber', 30, 163, 464), (42, 'umber', 30, 189, 463), (36, 'grey', 29, 230, 463), (-37, 'umber', 30, 190, 478, 7),
               (-39, 'umber', 29, 251, 464), (-64, 'umber', 29, 288, 484), (71, 'brown', 28, 43, 491, 5, 4),
               (18, 'umber', 28, 77, 513, -2), (17, 'umber', 30, 163, 513), (1, 'brown', 28, 221, 523), (11, 'umber', 28, 248, 515),
               (29, 'rust', 28, 43, 515, -9)),
}
# the first of these hang over the kit's foot, and there nothing is seen of its own stones: (first column, first row, past the last)
OVER_THE_KIT, SHUT = 2, ((90, 47, 117, 55), (222, 47, 252, 55))


def laid(place):
    """The stones that are put there, as the band of light falls on them, and nothing between them."""
    top, past = place['rows']
    out = bare(past - top, WIDTH)
    for at, (number, kind, light, column, row, *longer) in enumerate(place['stones']):
        piece = single(number, kind, light, *longer)
        piece[..., STONE] = np.sign(piece[..., STONE]) * (place['first'] + at)
        lay(out, piece, column, row - top)
    out = in_the_light(out, top)
    out[out[..., STONE] <= 0, LIGHT] *= place['joint']

    return out


def across(wall, place):
    """`wall`: all of the hall from its first row down."""
    top, past = place['rows']
    rows, joint = wall[top:past], JOINT * place['joint']
    names = rows[..., STONE].copy()
    whole = [(lifted(rows, number), np.nonzero(names == number)[1].min(), row) for number, row in place['whole']]
    rows[np.isin(np.abs(names), [*place['gone'], *(number for number, _row in place['whole'])])] = (joint, 0, 0)

    crossing = laid(place)
    lay(rows, np.dstack([crossing, (crossing[..., STONE] != 0) * 255.0]), *first_of(crossing))
    for piece, column, row in whole:
        lay(rows, piece, column, row - top)
    bare_ones = rows[..., STONE] == 0
    rows[bare_ones, LIGHT] = joint


def first_of(layer):
    """The column and the row of the first pixels any stone of it has."""
    stones = layer[..., STONE] > 0

    return stones.any(0).argmax(), stones.any(1).argmax()


def over_the_kit():
    """What hangs over the kit's foot, where it is, and the first row of both."""
    layer, top = laid(ROOF), ROOF['rows'][0]
    there = np.isin(np.abs(layer[..., STONE]), ROOF['first'] + np.arange(OVER_THE_KIT))
    for x0, y0, x1, y1 in SHUT:
        there[y0 - top:y1 - top, x0:x1] = True

    return layer, there, top
