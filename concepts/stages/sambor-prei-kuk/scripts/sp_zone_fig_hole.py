"""What lies in the cellar under the Fig Ruin's last floor, before that gives way (`sp_zone_fig_floor.py`) and after:

    dress/fi-cellar     broken brick down its left side, blocks of laterite and earth down its right, nothing carved

    python3 sp_zone_fig_hole.py [--look]
"""
import numpy as np
from PIL import Image

from sp_dress_kit import dice, folded, save
from sp_zone_fig_draw import CLAY, EARTH, LATERITE, blank, brick, dot, looked, only_looking, root

CELLAR = (112, 44)
SHADE = np.array((30, 46, 56), float)
# (left, top, width, height), from the back to the front
BRICKS = [
    (0, 12, 9, 6), (3, 19, 11, 5), (0, 25, 8, 5), (9, 25, 10, 5), (2, 31, 11, 5), (14, 31, 9, 5), (25, 32, 9, 4),
    (0, 37, 9, 6), (10, 37, 12, 6), (23, 37, 10, 6), (35, 39, 8, 4),
]
BLOCKS = [
    (100, 14, 12, 8), (88, 23, 12, 7), (101, 23, 11, 8), (80, 31, 8, 4), (95, 32, 17, 6), (74, 35, 18, 8), (93, 39, 19, 4),
]


def earth(values, spans, rng):
    """loose earth in a low heap: (left, right, how high it stands in its middle)"""
    foot = values.shape[0]
    for left, right, high in spans:
        for x in range(left, right):
            tall = high * np.sin(np.pi * (x - left + 0.5) / (right - left)) ** 0.7 + rng.uniform(-0.6, 0.6)
            for up in range(max(1, int(tall))):
                tone = 1 if up >= int(tall) - 1 else 2 if rng.random() < 0.75 else 3
                dot(values, x, foot - 1 - up, EARTH[tone])


def heaps():
    rng = dice('fi-cellar')
    values = blank(*CELLAR)
    earth(values, [(26, 62, 5), (58, 98, 7)], rng)
    for box in BRICKS:
        brick(values, box, rng, CLAY, chipped=0.7)

    for box in BLOCKS:
        brick(values, box, rng, LATERITE, chipped=0.5)

    earth(values, [(4, 20, 3), (40, 58, 3), (84, 110, 4)], rng)
    root(values, [(110, 8, 1.8), (104, 13, 1.6), (103, 22, 1.4), (97, 29, 1.2), (98, 39, 0.8)], rng)
    root(values, [(2, 6, 1.6), (6, 14, 1.4), (4, 22, 1.2), (9, 30, 0.8)], rng)

    return values


def in_shade(values, share):
    """toward the cellar's own dark, `share` a number or one for each pixel"""
    lit = np.broadcast_to(np.asarray(share, float), values.shape[:2])[..., None]
    solid = values[..., 3] > 0
    values[solid, :3] = (values[..., :3] * lit + SHADE * (1 - lit))[solid]

    return values


def cellar():
    return folded(Image.fromarray(in_shade(heaps(), 0.62), 'RGBA'), 18)


def main():
    made = {'fi-cellar': cellar()}
    looked(made, 8)
    if not only_looking():
        save(made['fi-cellar'], 'fi-cellar')


if __name__ == '__main__':
    main()
