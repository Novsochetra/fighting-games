"""Two hand-made plants of the Fig Ruin:

    dress/fi-stump      a fig's foot whose trunk broke off long ago: bark standing in splinters round a dark
                        hollow, moss on its lip (the roots are root-arch-b's own)
    taro                big leaves on long stalks, for the dark things in front of the fight (sp_layers_east_fig_front.py)

    python3 sp_zone_fig_stump.py [--look]
"""
import numpy as np
from PIL import Image

import sp_art as art
from sp_dress_kit import dice, save
from sp_zone_fig_draw import BARK, MOSS, blank, dot, looked, only_looking, root

HOLLOW = [(74, 62, 50), (50, 48, 46), (36, 40, 44)]
# the row the bark ends at on each side of the hollow, from left to right: before it, and behind it
NEAR = [(13, 9), (15, 3), (16, 1), (18, 6), (19, 11), (22, 16), (25, 20), (28, 16), (30, 13), (32, 8), (33, 7), (36, 17)]
FAR = [(13, 9), (18, 6), (20, 5), (22, 11), (25, 9), (28, 4), (30, 10), (32, 8), (36, 17)]
LEAF = [(150, 176, 84), (104, 140, 62), (66, 102, 54), (40, 72, 52)]


def line(points, x):
    return int(round(np.interp(x, *zip(*points))))


def stump():
    rng = dice('fi-stump')
    values = np.asarray(Image.open(art.GAME / 'backdrops/sambor-prei-kuk/dress/root-arch-b.png').convert('RGBA')).copy()
    for x in range(values.shape[1]):
        near, far = line(NEAR, x), min(line(NEAR, x), line(FAR, x) + int(rng.integers(0, 2)))
        whole = values[:, x, 3] > 0
        values[:min(near, 24), x] = 0
        if not 13 <= x <= 36:
            continue

        for y in range(far, near):
            depth = y - far
            if whole[y]:
                dot(values, x, y, BARK[2] if depth == 0 else HOLLOW[min(2, depth // 3)])

        if whole[near]:
            dot(values, x, near, BARK[0] if x < 27 else BARK[1])
            if near > 12 and rng.random() < 0.6:
                for down in range(int(rng.integers(1, 4))):
                    dot(values, x, near + down, MOSS[min(2, down)])

    return Image.fromarray(values, 'RGBA')


def leaf(values, tip, stalk, size, rng):
    """one heart-shaped blade hung from its stalk, its left half in the light, a pale rib down it"""
    wide, long = size
    (tx, ty), side = tip, 1 if tip[0] > stalk else -1
    for v in range(long):
        share = v / (long - 1)
        half = wide / 2 * np.sin(np.pi * min(1, share * 0.8 + 0.2)) ** 0.75 + rng.uniform(-0.35, 0.35)
        middle = tx + side * v * 0.42
        for x in range(round(middle - half), round(middle + half) + 1):
            away = (x - middle) / max(1, half)
            tone = 0 if abs(x - middle) < 0.6 else 1 if away < -0.1 else 2
            if tone and (v - round(abs(x - middle))) % 5 == 0:
                tone += 1

            dot(values, x, ty + v, LEAF[min(3, tone)])


def taro():
    rng = dice('fi-taro')
    values = blank(58, 46)
    blades = [((12, 14), 26, (17, 19)), ((44, 8), 30, (19, 21)), ((27, 1), 28, (16, 18)), ((49, 27), 32, (12, 13)), ((9, 31), 25, (11, 11))]
    for (tx, ty), foot, _ in blades:
        root(values, [(foot, 45, 1.3), ((foot * 2 + tx) / 3, (45 + ty * 2) / 3, 1.0), (tx, ty + 2, 0.7)], rng, [*LEAF, LEAF[3]])

    for tip, foot, size in blades:
        leaf(values, tip, foot, size, rng)

    return Image.fromarray(values, 'RGBA')


def main():
    made = {'fi-stump': stump()}
    looked({**made, 'taro': taro()}, 8)
    if not only_looking():
        save(made['fi-stump'], 'fi-stump')


if __name__ == '__main__':
    main()
