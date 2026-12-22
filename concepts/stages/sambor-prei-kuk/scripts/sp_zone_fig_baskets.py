"""The spoil the diggers have carried into the Fig Ruin's lantern vault (`dress/fi-baskets.png`): three baskets of
red earth, no two of a size, dark at the rim and down their far sides, so they stand clear of the amber floor.

    python3 sp_zone_fig_baskets.py [--look]
"""
import numpy as np
from PIL import Image

from sp_dress_kit import SINK, dice, save
from sp_zone_fig_draw import blank, dot, looked, only_looking

SIZE = (58, 27)
LINE = (34, 36, 42)
SHADOW = (40, 42, 44)
# lit straw, body, the weave's gaps, the far side
STRAW = [(150, 116, 74), (108, 80, 56), (74, 58, 48), (50, 48, 50)]
SPOIL = [(176, 112, 74), (138, 82, 58), (102, 62, 52), (70, 52, 52)]
# (middle, half its rim, how tall its body is, how high its earth is heaped)
BASKETS = [(43, 10, 11, 7), (11, 9, 10, 6), (27, 8, 8, 8)]


def heap(values, basket, rim, rng):
    middle, half, _, high = basket
    for x in range(middle - half + 1, middle + half):
        share = (x - middle) / half
        tall = high * (1 - abs(share) ** 1.6) + rng.uniform(-0.5, 0.5)
        for up in range(max(1, round(tall))):
            turned = share * 1.5 - up / high * 0.6 + rng.uniform(-0.25, 0.25)
            dot(values, x, rim - 1 - up, SPOIL[0 if turned < -0.7 else 1 if turned < 0.1 else 2 if turned < 0.9 else 3])


def body(values, basket, rim):
    middle, half, tall, _ = basket
    for down in range(tall):
        wide = half - 1 - round(3 * (down / tall) ** 2.2)
        for x in range(middle - wide - 1, middle + wide + 2):
            across = x - middle
            if abs(across) > wide:
                dot(values, x, rim + 1 + down, LINE)
                continue

            # bands of split cane, over and under the stakes in turn
            over = (down // 2 + (across + 40) // 3) % 2 == 0
            tone = 0 if over and across < -wide * 0.35 else 1 if over else 2
            dot(values, x, rim + 1 + down, STRAW[min(3, tone + (across > wide * 0.3) + (across > wide * 0.7) + (down > tall - 3))])

    for x in range(middle - half, middle + half + 1):
        dot(values, x, rim - 1, STRAW[0 if x < middle + 2 else 1])
        dot(values, x, rim, STRAW[1 if x < middle - 2 else 2])
        dot(values, x, rim + 1, LINE)


def baskets():
    values, foot = blank(*SIZE), SIZE[1] - SINK
    for x in range(3, SIZE[0] - 1):
        for row in range(foot, foot + 2 if 6 < x < SIZE[0] - 4 else foot + 1):
            dot(values, x, row, SHADOW)

    for basket in BASKETS:
        rim = foot - basket[2] - 1
        heap(values, basket, rim, dice(f'fi-baskets-{basket[0]}'))
        body(values, basket, rim)

    return Image.fromarray(values, 'RGBA')


def main():
    made = {'fi-baskets': baskets()}
    looked(made, 14)
    if not only_looking():
        save(made['fi-baskets'], 'fi-baskets')


if __name__ == '__main__':
    main()
