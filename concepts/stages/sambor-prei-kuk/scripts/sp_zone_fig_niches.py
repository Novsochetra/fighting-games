"""The holes in the Fig Ruin's brick that are not the candle niche again, each drawn to its own spot:

    fi-recess        a shallow blind recess over a row of candles, a brick out of its sill; they light it from under
    fi-slit          a loophole a hand wide with one small oil lamp on its sill
    fi-niche-broken  a niche whose arch has come down on one side, one lamp left in it, a fern where the brick was

    python3 sp_zone_fig_niches.py [--look]
"""
import numpy as np
from PIL import Image

import sp_art as art
from sp_dress_kit import dice, save
from sp_zone_fig_draw import blank, brick, dot, looked, only_looking

# the ruin's brick by lamplight, and the same in the hole's own shade
WARM = [(196, 128, 80), (164, 100, 66), (136, 82, 60), (100, 66, 56), (62, 54, 56)]
INSIDE = [(138, 96, 68), (110, 80, 66), (84, 74, 70), (66, 72, 76), (54, 64, 72)]
JOINT = (42, 52, 60)
CLAY = [(190, 120, 76), (146, 84, 58), (96, 62, 54)]
FLAME = [(160, 72, 34), (232, 142, 52), (255, 220, 140)]


def back_wall(values, box, light):
    """the brick at the back of a hole: its joints seen, nearest the `light` warm, and never a flat dark shape"""
    left, top, right, foot = box
    for y in range(top, foot):
        for x in range(left, right):
            joint = (y - top) % 4 == 3 or (x + (y - top) // 4 * 3) % 7 == 0
            away = np.hypot((x - light[0]) * 0.9, y - light[1]) / 3.2
            shade = min(4, int(away) + (y - top < 3) + (x - left < 2))
            dot(values, x, y, JOINT if joint and shade > 1 else INSIDE[min(4, shade + joint)])


def frame(values, stones, rng):
    for stone in stones:
        brick(values, stone, rng, WARM, chipped=0.35)


def lamp(values, x, foot):
    """a clay saucer with a spout, a flame of five pixels on it"""
    for dx, tone in ((0, 1), (1, 0), (2, 0), (3, 1), (4, 1), (5, 2)):
        dot(values, x + dx, foot, CLAY[tone])

    for dx in (1, 2, 3, 4):
        dot(values, x + dx, foot + 1, CLAY[2])

    for dx, dy, tone in ((0, -1, 1), (0, -2, 2), (0, -3, 1), (0, -4, 0), (1, -2, 1), (-1, -1, 0)):
        dot(values, x + dx, foot + dy, FLAME[tone])


def recess():
    rng, values = dice('fi-recess'), blank(27, 21)
    back_wall(values, (5, 4, 22, 17), (13, 22))

    # a stepped head of three courses, as the ruin's own arches are
    frame(values, [(1, 5, 4, 5), (1, 11, 4, 5), (22, 5, 4, 4), (22, 10, 3, 6), (4, 1, 6, 3), (11, 0, 6, 3), (18, 1, 5, 3)], rng)
    frame(values, [(0, 17, 8, 3), (16, 17, 10, 3)], rng)

    # where the sill's middle brick was
    for x in range(9, 16):
        dot(values, x, 17, INSIDE[1 + (x % 3 == 0)])
        dot(values, x, 18, WARM[3 - (x % 4 == 1)])
        dot(values, x, 19, JOINT)

    return Image.fromarray(values, 'RGBA')


def slit():
    rng, values = dice('fi-slit'), blank(17, 27)
    back_wall(values, (5, 3, 11, 23), (7, 20))
    frame(values, [(1, 3, 4, 5), (0, 9, 5, 4), (1, 14, 4, 4), (0, 19, 5, 3), (11, 3, 4, 4), (11, 8, 5, 5), (11, 14, 4, 4), (11, 19, 5, 3)], rng)
    frame(values, [(3, 0, 10, 2), (1, 23, 6, 3), (8, 23, 7, 3)], rng)
    lamp(values, 6, 21)

    return Image.fromarray(values, 'RGBA')


def grown(values, name, at):
    """one of the ruin's own ferns, rooted where a brick was"""
    out = Image.fromarray(values, 'RGBA')
    out.alpha_composite(Image.open(art.GAME / f'backdrops/sambor-prei-kuk/dress/{name}.png').convert('RGBA'), at)

    return out


def broken():
    rng, values = dice('fi-niche-broken'), blank(30, 25)
    back_wall(values, (6, 5, 23, 21), (12, 18))
    # the arch stands on its left side; on the right its bricks are gone, back to a ragged edge of the core
    frame(values, [(1, 6, 5, 4), (0, 11, 6, 4), (1, 16, 5, 4), (3, 2, 6, 3), (10, 1, 5, 3)], rng)
    for y, left, right in ((3, 17, 20), (4, 17, 22), (5, 22, 25), (6, 22, 26), (7, 22, 25), (8, 22, 24), (9, 22, 25), (10, 22, 26), (11, 22, 27), (12, 22, 26)):
        for x in range(left, right):
            dot(values, x, y, JOINT if x == right - 1 or y % 4 == 3 else INSIDE[2 + (y < 7)])

    frame(values, [(23, 13, 5, 3), (23, 17, 6, 3)], rng)
    frame(values, [(0, 21, 9, 3), (10, 21, 8, 3), (19, 21, 9, 3)], rng)
    # two of the fallen ones lie on its sill
    brick(values, (17, 17, 6, 3), rng, WARM)
    lamp(values, 10, 19)

    return grown(values, 'wall-fern-a', (19, 1))


def main():
    made = {'fi-recess': recess(), 'fi-slit': slit(), 'fi-niche-broken': broken()}
    looked(made, 14)
    if not only_looking():
        for name, image in made.items():
            save(image, name)

    print({name: image.size for name, image in made.items()})


if __name__ == '__main__':
    main()
