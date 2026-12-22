"""The low blind arch in the wide brick face under the road into the Fig Ruin (`dress/fi-blind-arch.png`): two rings
of plain brick that carried the wall over a soft spot, walled up behind, its filling fallen out at one side where a
root of the fig has come through and gone down over the sill, ferns in the wet of its foot. Nothing carved.

    python3 sp_zone_fig_blind_arch.py [--look]
"""
import numpy as np
from PIL import Image

import sp_art as art
from sp_dress_kit import dice, save
from sp_zone_fig_blind_rings import BRICK, FLAT, FOOT, INNER, JOINT, MIDDLE, SIZE, inside, jambs, polar, ringed
from sp_zone_fig_draw import BARK, blank, brick, dot, looked, only_looking, root
from sp_zone_fig_ledge import bent, rimmed

FILL = [(132, 90, 68), (108, 76, 64), (86, 68, 64), (62, 64, 68), (44, 54, 62)]
EARTH = [(86, 70, 58), (64, 58, 54), (46, 52, 54), (34, 44, 50)]
SILL = [(196, 176, 132), (158, 140, 108), (122, 112, 92), (84, 86, 80), (46, 56, 60)]
MOSS = [(176, 176, 92), (128, 138, 74), (84, 102, 66)]
# where the filling is gone: the column it still reaches from the left, course by course from the crown down
STANDS = (60, 46, 41, 43, 38, 34, 37, 33)
COURSE = 4


def filled(values, rng):
    """the wall it was closed with, set back: the arch's own shade lies on its top and left, the day on its foot"""
    top = MIDDLE[1] - int(INNER * FLAT)
    for y in range(top, FOOT):
        course = (y - top) // COURSE
        ends = STANDS[min(len(STANDS) - 1, course)]
        for x in range(MIDDLE[0] - INNER, MIDDLE[0] + INNER):
            if not inside(x, y):
                continue

            far, turn = polar(x, y)
            under = INNER - far if y < MIDDLE[1] else x + 0.5 - MIDDLE[0] + INNER
            shade = 2 if under < 3 and (turn > 0.9 or y >= MIDDLE[1]) else 1 if under < 6 and turn > 1.2 else 0
            if x >= ends:
                tone = min(3, 1 + (rng.random() < 0.4) + (x < ends + 3) + (shade > 1))
                dot(values, x, y, EARTH[tone])
                continue

            shift = course * 5 % 9
            joint = (y - top) % COURSE == COURSE - 1 or (x + shift) % 9 == 0
            tone = (0 if (y - top) % COURSE == 0 else 1 + ((x + shift) // 9 + course) % 2) + shade
            dot(values, x, y, JOINT if joint else FILL[0 if x == ends - 1 and shade == 0 else min(4, tone)])


def silled(values, rng):
    """three flat stones it stands on, moss on their lip, the bricks of the filling that came down on them"""
    for x, wide in ((6, 21), (28, 17), (46, 20)):
        for row in range(6):
            for i in range(wide):
                tone = 0 if row == 0 else 1 if row < 3 else 2 if row < 5 else 4
                tone += (i > wide - 3) + (rng.random() < 0.1)
                dot(values, x + i, FOOT + row, SILL[min(4, int(tone))])

            dot(values, x + wide, FOOT + row, JOINT)

    for box in ((47, 41, 7, 3), (41, 41, 5, 3), (50, 38, 6, 3)):
        brick(values, box, rng, BRICK, chipped=0.7)

    for x in (*range(7, 19), *range(30, 36), *range(56, 66)):
        for down in range(int(rng.integers(1, 4))):
            dot(values, x, FOOT + down, MOSS[min(2, down)])


def crowned(values):
    """moss on what of the outer ring lies flat enough to hold the wet"""
    for x in range(20, 52):
        solid = np.nonzero(values[:, x, 3])[0]
        if len(solid) and (x * 7) % 11 < 8:
            for down in range(1 + (x * 5 % 7 < 3)):
                dot(values, x, solid[0] + down, MOSS[down])


def rooted(values, rng):
    grown = [
        [(54, 20, 0.8), (51, 25, 1.7), (46, 30, 2.1), (44, 37, 2), (47, 44, 1.9), (45, 51, 1.6), (40, 57, 1.2), (41, 65, 0.6)],
        [(46, 31, 1.4), (39, 29, 1.1), (33, 33, 0.9), (27, 32, 0.5)],
        [(46, 45, 1.5), (52, 46, 1.4), (59, 44, 1.2), (66, 47, 0.8), (68, 55, 0.5)],
        [(45, 50, 1.1), (50, 55, 0.9), (50, 62, 0.5)],
    ]
    for points in reversed(grown):
        lying = blank(*SIZE)
        root(lying, bent(points), rng, BARK)
        lying = rimmed(lying)
        values[lying[..., 3] > 0] = lying[lying[..., 3] > 0]


def arch():
    rng, values = dice('fi-blind-arch'), blank(*SIZE)
    filled(values, rng)
    jambs(values, rng)
    ringed(values, rng)
    crowned(values)
    silled(values, rng)
    rooted(values, rng)

    out = Image.fromarray(values, 'RGBA')
    for name, at, turned in (('wall-fern-b', (15, 29), False), ('wall-fern-a', (60, 32), True)):
        fern = Image.open(art.GAME / f'backdrops/sambor-prei-kuk/dress/{name}.png').convert('RGBA')
        out.alpha_composite(fern.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if turned else fern, at)

    return out


def main():
    made = {'fi-blind-arch': arch()}
    looked(made, 12, (86, 62, 54, 255))
    if not only_looking():
        save(made['fi-blind-arch'], 'fi-blind-arch')


if __name__ == '__main__':
    main()
