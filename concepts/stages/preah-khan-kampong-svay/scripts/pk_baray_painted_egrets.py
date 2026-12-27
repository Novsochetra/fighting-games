"""The egrets of the last water (`fx/egret-day-*`), five of `baray-things`, turned to the way they fly off: one stands, one drinks, and
three are of one beat of its wings. The two that sit are kept as painted as well, as they look back.

    ~/flux3-env/bin/python pk_baray_painted_egrets.py
"""
import numpy as np

from pk_baray_painted_tones import graded, in_few, ink, kept
from pk_wall_painted_cut import LUMA, flip, keyed, lay_on, painting
from pk_wall_painted_stones import parts

THINGS = 'baray-things'
HIGH, WIDE = 26, 32
# each one's box on the sheet, and the row of its picture its first one lies on: the wings beat round one back
STANDS, DRINKS = ((330, 8, 344, 32), 2), ((330, 40, 350, 58), 8)
UP, LEVEL, DOWN = ((330, 66, 359, 88), 0), ((330, 96, 360, 108), 9), ((330, 116, 359, 136), 7)
# the last one was given another eye: it wears the head of the first of the beat
HEAD, NECK = (330, 75, 338, 80), 1

# a leg is darker than this, and no bird leaves crumbs so small beside it
LEG, LEG_LIGHT, CRUMB = '#4a1c20', 84, 4
BEAK, BEAK_WIDE = '#e88a3c', 5

COLOURED = (('#fdf0d6', '#fbf4df'), ('#fce4c4', '#efe5c8'), ('#f3cda2', '#d8caa6'), ('#e5ae7c', '#b5a482'), ('#f0a44a', '#e8a33e'),
            ('#d2602e', '#c8762e'), ('#4a1c20', '#43352c'), ('#6b2530', '#54443a'))


def off_the_key(box):
    """The key has eaten into thin legs and beaks: what is dark there is one of them, whatever its tint."""
    x0, y0, x1, y1 = box
    raw, art = painting(THINGS)[y0:y1, x0:x1], keyed(painting(THINGS), box)
    leg = (raw @ LUMA < LEG_LIGHT) & (raw[..., 0] < 190)
    art[leg] = (*ink(LEG), 255)
    art[:, :BEAK_WIDE][leg[:, :BEAK_WIDE]] = (*ink(BEAK), 255)
    whole_ones = parts(art[..., 3] > 0)
    names, counts = np.unique(whole_ones, return_counts=True)
    art[np.isin(whole_ones, names[counts < CRUMB])] = 0

    return art


def bird(box, top):
    art, out = off_the_key(box), np.zeros((HIGH, WIDE, 4))
    if box == DOWN[0]:
        art[:4, :8] = 0
        lay_on(art, off_the_key(HEAD), 0, NECK - 1)

    return lay_on(out, art, (WIDE - art.shape[1]) // 2, top)


def birds():
    left = [bird(*place) for place in (STANDS, DRINKS, UP, LEVEL, DOWN)]

    return [flip(one) for one in left] + left[:2]


if __name__ == '__main__':
    sheet = in_few(graded(np.concatenate(birds(), 1), COLOURED), 14, rounds=0)
    for number in range(sheet.shape[1] // WIDE):
        kept(f'egret-day-{number}', sheet[:, number * WIDE:(number + 1) * WIDE], folder='fx')
