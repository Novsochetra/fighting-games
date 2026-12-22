"""Small things of the Fig Ruin's own, each drawn at its own pixels:

    fi-fig-heap     ripe figs the macaques have heaped on a slab, a leaf under them, one bitten open
    fi-fig-few      three figs and a fallen leaf, on the ledge by the tower
    fi-dragonfly    two frames: a size down from `dragonfly`, dull teal, so it does not outshine the seep
    fi-shelf        a low wide shelf let into the undercroft's wall: a row of clay bowls, one of them alight

    python3 sp_zone_fig_small.py [--look]
"""
import numpy as np
from PIL import Image

from sp_dress_kit import dice, grounded, save
from sp_zone_fig_draw import blank, brick, dot, looked, only_looking
from sp_zone_fig_niches import CLAY, FLAME, WARM, back_wall

FIG = [(236, 164, 98), (206, 108, 66), (164, 76, 58), (110, 58, 54)]
FLESH = [(250, 214, 160), (222, 120, 92)]
STALK = (92, 98, 60)
LEAF = [(176, 178, 96), (128, 138, 76), (90, 106, 68), (56, 72, 62)]
FRUIT = ('.s..', '.ab.', 'aabc', 'abbc', '.bcd')
OPEN = ('.s..', '.ab.', 'affc', 'arfc', '.bcd')
# a leaf lying flat, seen from the side: its near edge curled up off the ground
FLAT = ('....aa......', '..aarrbba...', 'aarrbbbccba.', '.bbcccd..dcb')
WINGS = (('aa....a.', '.ba.ab..', '..bbb...', '.cddddcc', '..b.....'), ('........', '.aa..aa.', '..bbab..', '.cddddcc', '..a.b...'))
WING = {'a': (138, 184, 184), 'b': (92, 142, 150), 'c': (58, 92, 104), 'd': (40, 62, 74)}


def laid(values, x, y, shape, tones, turned=False):
    for row, line in enumerate(shape):
        for column, mark in enumerate(line[::-1] if turned else line):
            if mark != '.':
                dot(values, x + column, y + row, tones[mark])


def fruit(values, x, foot, shape=FRUIT):
    tones = {**dict(zip('abcd', FIG)), 's': STALK, 'f': FLESH[0], 'r': FLESH[1]}
    laid(values, x, foot - len(shape) + 1, shape, tones)


def fallen(values, x, foot, turned=False):
    laid(values, x, foot - len(FLAT) + 1, FLAT, {'a': LEAF[0], 'r': LEAF[0], 'b': LEAF[1], 'c': LEAF[2], 'd': LEAF[3]}, turned)


def figs(name, size, leaves, fruits, bitten=()):
    values = blank(*size)
    foot = size[1] - 1
    for x, turned in leaves:
        fallen(values, x, foot, turned)

    for x, up in fruits:
        fruit(values, x, foot - up, OPEN if (x, up) in bitten else FRUIT)

    return grounded(Image.fromarray(values, 'RGBA'), 'fi', name, thick=0.7)


def heap():
    row = [(5, 0), (9, 0), (13, 0), (17, 0), (21, 0)]
    over = [(7, 3), (11, 4), (15, 3), (12, 7)]

    return figs('fi-fig-heap', (31, 13), [(0, False), (18, True)], [*over[:1], over[2], over[3], over[1], *row], {(17, 0), (7, 3)})


def few():
    return figs('fi-fig-few', (25, 7), [(9, True)], [(4, 0), (8, 0), (17, 1)], {(8, 0)})


def dragonfly(frame):
    values = blank(8, 5)
    laid(values, 0, 0, WINGS[frame], WING)

    return Image.fromarray(values, 'RGBA')


def bowl(values, x, foot, wide, lit=False):
    for dx in range(wide):
        dot(values, x + dx, foot - 2, CLAY[0 if dx < wide - 2 else 1])
        if 0 < dx < wide - 1:
            dot(values, x + dx, foot - 1, CLAY[1 if dx < wide // 2 else 2])

        if 1 < dx < wide - 2:
            dot(values, x + dx, foot, CLAY[2])

    if lit:
        for dx, up, tone in ((0, 3, 1), (0, 4, 2), (0, 5, 2), (0, 6, 1), (0, 7, 0), (1, 4, 1), (1, 5, 0), (-1, 4, 0)):
            dot(values, x + wide // 2 + dx, foot - up, FLAME[tone])


def shelf():
    rng, values = dice('fi-shelf'), blank(38, 21)
    back_wall(values, (4, 4, 34, 17), (14, 13))
    for x in range(4, 34):
        values[4, x, :3] = values[4, x, :3] * 0.7

    # one long brick laid over the hole, the wall's own round it, one of them slipped
    for stone in ((2, 0, 11, 3), (14, 0, 13, 3), (28, 1, 8, 3), (0, 4, 4, 5), (0, 10, 4, 6), (34, 5, 4, 5), (34, 11, 3, 5)):
        brick(values, stone, rng, WARM, chipped=0.3)

    for stone in ((0, 17, 12, 3), (13, 17, 9, 3), (23, 17, 14, 3)):
        brick(values, stone, rng, WARM, chipped=0.2)

    bowl(values, 6, 16, 6)
    bowl(values, 12, 16, 7, lit=True)
    bowl(values, 21, 16, 5)
    # the last one lies on its side
    for dx, dy, tone in ((28, 12, 0), (29, 11, 0), (29, 12, 1), (29, 13, 1), (30, 12, 1), (30, 13, 2), (28, 14, 1), (29, 14, 2), (30, 14, 2), (28, 13, 2), (31, 14, 2)):
        dot(values, dx, dy + 2, CLAY[tone])

    return Image.fromarray(values, 'RGBA')


def main():
    made = {'fi-fig-heap': heap(), 'fi-fig-few': few(), 'fi-shelf': shelf(), **{f'fi-dragonfly-{at}': dragonfly(at) for at in (0, 1)}}
    looked(made, 12)
    if not only_looking():
        for name, image in made.items():
            save(image, name)

    print({name: image.size for name, image in made.items()})


if __name__ == '__main__':
    main()
