"""Small pieces of the Fig Ruin drawn by hand in the fig kit's own colours (`dress/<name>.png`):

    fi-pier         a square brick pier under a corbel, 40 over its floor: the undercroft's and the vaults'
    fi-heave-a, -b  a paving slab a root has heaved up off the walk, the root's knuckle under it

    python3 sp_zone_fig_pieces.py [--look]
"""
import numpy as np
from PIL import Image

from sp_dress_kit import dice, grounded, save
from sp_zone_fig_draw import blank, dot, looked, only_looking

MORTAR = (40, 49, 53)
EDGE = (26, 35, 44)
BRICK = [(160, 116, 79), (136, 92, 65), (119, 83, 62), (102, 75, 60), (91, 64, 56)]
TEAL = np.array((44, 70, 82), float)
MOSS = [(80, 90, 60), (62, 75, 68)]
PAVE = [(203, 180, 145), (191, 170, 126), (174, 159, 107), (155, 150, 93), (138, 141, 84), (116, 118, 74)]
ROOT = [(196, 188, 156), (160, 152, 124), (128, 124, 96), (96, 98, 62)]
DARK, DIM = (22, 30, 38), (48, 56, 58)
BED = [(112, 80, 62), (82, 64, 58)]


def course(values, rng, y, x0, x1, offset):
    # one course of bricks three rows deep on a row of mortar, each brick lit along its top and left
    x = x0 - offset
    while x < x1:
        long = int(rng.integers(5, 8))
        body = BRICK[int(rng.integers(1, 4))]
        for bx in range(max(x, x0), min(x + long, x1)):
            for by in range(3):
                lit = by == 0 or bx == max(x, x0)
                dot(values, bx, y + by, BRICK[0] if lit and by == 0 else body if not lit else BRICK[1])

            dot(values, bx, y + 3, MORTAR)

        if x + long < x1:
            for by in range(4):
                dot(values, x + long, y + by, MORTAR)

        x += long + 1


def shaded(values, x0, x1, share=0.42):
    # the side away from the light: the right third of a mass takes the cool shade
    span = x1 - x0
    for x in range(x0, x1):
        cool = max(0.0, (x - x0) / span - 0.6) / 0.4 * share
        solid = values[:, x, 3] > 0
        values[solid, x, :3] = (values[solid, x, :3] * (1 - cool) + TEAL * cool).astype(np.uint8)


def outlined(values):
    solid = values[..., 3] > 0
    edge = np.zeros_like(solid)
    edge[:, 1:] |= solid[:, 1:] & ~solid[:, :-1]
    edge[:, :-1] |= solid[:, :-1] & ~solid[:, 1:]
    values[edge & solid, :3] = EDGE


def pier():
    rng = dice('fi-pier')
    values = blank(26, 41)
    for y, x0, x1 in ((0, 0, 26), (4, 2, 24), (8, 5, 21)):
        course(values, rng, y, x0, x1, (y // 4) % 2 * 3)

    for row, y in enumerate(range(12, 37, 4)):
        course(values, rng, y, 6, 20, 3 if row % 2 else 0)

    course(values, rng, 37, 4, 22, 2)
    values[40, 4:22] = (*MORTAR, 255)
    for x, y in ((7, 18), (8, 30), (16, 13), (11, 26)):
        dot(values, x, y, MOSS[int(rng.integers(2))])

    shaded(values, 0, 26)
    outlined(values)

    return grounded(Image.fromarray(values, 'RGBA'), 'fi', 'fi-pier', thick=0.6)


def slab(values, x0, x1, rise, lift):
    # a slab of paving tipped up from its left end, its lit top and its face, and the dark under it
    for x in range(x0, x1):
        top = lift - round((x - x0) * rise)
        dot(values, x, top, PAVE[0] if x < x1 - 2 else PAVE[2])
        dot(values, x, top + 1, PAVE[1])
        for y in range(top + 2, top + 4):
            dot(values, x, y, PAVE[3] if (x + y) % 5 else PAVE[4])

        dot(values, x, top + 4, PAVE[5])


def hollow(values, x0, x1, foot):
    # what is seen under a tipped slab: its own dark close below it, the light that gets in along the
    # floor, bricks of the old bed, and an end that crumbles away
    for x in range(x0, x1):
        under = int(np.nonzero(values[:, x, 3])[0].max()) + 1
        for y in range(under, foot):
            if x < x1 - (0, 2, 1, 4, 2, 3, 1)[(foot - y) % 7]:
                dot(values, x, y, DIM if y - under > 2 else DARK)

    for x, wide in ((x1 - 10, 4), (x1 - 17, 5)):
        for bx in range(x, x + wide):
            dot(values, bx, foot - 3, BED[0] if bx < x + wide - 1 else BED[1])
            dot(values, bx, foot - 2, BED[1])


def knuckle(values, cx, top, wide):
    for y in range(top, top + 5):
        reach = wide - abs(y - top - 2)
        for x in range(cx - reach, cx + reach + 1):
            tone = 0 if x < cx - reach // 2 and y == top else 1 if x < cx else 2 if x < cx + reach else 3
            dot(values, x, y, ROOT[tone])


def heave(name, width, rise, flip):
    values = blank(width, 14)
    slab(values, 2, width - 5, rise, 9)
    hollow(values, 2, width - 5, 14)
    knuckle(values, width - 9, 6, 4)
    for x, y in ((width - 4, 9), (1, 9), (width - 3, 6)):
        dot(values, x, y, PAVE[2])

    dot(values, width - 5, 4, MOSS[0])
    image = Image.fromarray(values, 'RGBA')
    image = image.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if flip else image

    return grounded(image, 'fi', name, thick=0.8)


def build():
    return {
        'fi-pier': pier(),
        'fi-heave-a': heave('fi-heave-a', 34, 0.3, False),
        'fi-heave-b': heave('fi-heave-b', 24, 0.34, True),
    }


def main():
    made = build()
    looked(made)
    if not only_looking():
        for name, image in made.items():
            save(image, name)

    print({name: image.size for name, image in made.items()})


if __name__ == '__main__':
    main()
