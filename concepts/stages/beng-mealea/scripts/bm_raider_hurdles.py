"""A Thorn Bearer's hurdle drawn anew at the size of the scenery, one pixel a world pixel, as one drawn for his sheet
and halved would lose its canes: whole and half broken. The one he leaves where he falls is bm_raider_left_hurdle.py.

    <python> bm_raider_hurdles.py

writes assets/backdrops/beng-mealea/dress/hurdle-0.png and hurdle-1.png.
"""
import numpy as np
from PIL import Image

from bm_raider_inks import CLEAR, INKS, OUTLINE
from bm_raider_layers import rim_of
from bm_save import BACKDROPS, home_of

KEY = dict(
    c='cane', m='cane_mid', s='cane_shade', d='cane_dark', w='cream', l='skin_light', r='skin', n='brown', k='line',
)
# a cane's inks from left to right, and its height whole and half broken
CANES = (
    ('cms', 30, 29), ('cmd', 32, 31), ('ms', 28, 17), ('md', 31, 13), ('ms', 29, 20), ('sd', 30, 9),
)
JOINT = 8
FEET = 34
# (row over the floor, column, letters from left to right going up a row where they are split by a slash)
THORNS = (
    ((1, 12, 'l/ww'), (5, 12, 'l/lww'), (9, 12, 'l/ww'), (13, 12, 'l/lww'), (17, 12, 'l/ww'), (21, 12, 'l/lww'), (25, 12, 'l/lww'), (28, 12, 'l/ww'),
     (30, 0, 'w/w/.w'), (31, 3, 'l/w/.ww'), (29, 6, 'l/w/.w'), (31, 8, 'l/w/.ww')),
    ((1, 12, 'l/ww'), (5, 12, 'l/lww'), (11, 9, 'l/ww'), (15, 10, 'l/lww'), (29, 0, 'w/w/.w'), (31, 3, 'l/w/.ww')),
)
# canes snapped over and rope ends hanging, a pixel at a time: (column, row over the floor, letters down)
LOOSE = (
    (),
    ((8, 16, 'cmm'), (9, 15, 'mss'), (10, 14, 'cms'), (11, 13, 'mms'), (12, 12, 'cmsd'), (13, 11, 'mmsd'), (14, 9, 'cms'),
     (15, 7, 'mms'), (16, 5, 'cw'), (6, 20, 'rn'), (7, 19, 'rn'), (8, 18, 'n')),
)
# the ropes of each state: row over the floor, how many columns they still hold
ROPES = (((5, 14), (20, 14)), ((5, 14), (20, 6)))
LEFT = 6


def dot(grid, x, y, letter):
    grid[FEET - y, LEFT + x] = CLEAR if letter == '.' else INKS['thornman'].at[KEY[letter]]


def canes(grid, state):
    left = 0
    for number, (tones, *heights) in enumerate(CANES):
        for y in range(heights[state]):
            joint = (y + number * 3) % JOINT
            for along, tone in enumerate(tones):
                dot(grid, left + along, y, 'd' if joint == 0 else 'c' if joint == 1 and along == 0 else tone)

        for along in range(len(tones)):
            dot(grid, left + along, heights[state] - 1 + (along == 0 and state > 0), 'c')

        left += len(tones)


def drawn(state):
    grid = np.full((FEET + 2, 25), CLEAR)
    canes(grid, state)
    for y, wide in ROPES[state]:
        for x in range(wide):
            dot(grid, x, y, 'l' if x % 4 == 1 else 'r')
            dot(grid, x, y - 1, 'n')

    for x, top, letters in LOOSE[state]:
        for down, letter in enumerate(letters):
            dot(grid, x, top - down, letter)

    for row, column, steps in THORNS[state]:
        along = 0
        for up, letters in enumerate(steps.split('/')):
            for letter in letters:
                if letter != '.':
                    dot(grid, column + along, row + up, letter)

                along += 1

            along = along - 1 if len(letters) == 1 and up else along

    return grid


def picture(state):
    grid = np.pad(drawn(state), 1, constant_values=CLEAR)
    solid = grid != CLEAR
    out = np.zeros((*grid.shape, 4), np.uint8)
    out[solid] = np.column_stack([INKS['thornman'].colours[grid[solid]], np.full(solid.sum(), 255)])
    out[rim_of(solid)] = (*OUTLINE, 255)

    return Image.fromarray(out)


def main():
    for state in range(2):
        whole = picture(state)
        cut = whole.crop(whole.getbbox())
        cut.save(home_of(BACKDROPS / f'dress/hurdle-{state}.png'), optimize=True)
        print(f'hurdle-{state}', cut.size)


if __name__ == '__main__':
    main()
