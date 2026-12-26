"""What grows and lies in the open moat, what stands half way to its shore, and the small things on the stones and
the quay, out of ChatGPT's sheets `grows-h`, `mid-h` and `quay-h`."""
import numpy as np

from bm_new_grade import cooled, graded
from bm_new_sheet import picture, pieces, saved, smaller

GAME = 'apps/web/games/steel-and-dust-2/assets/backdrops/beng-mealea'
# how far the wind (three frames, the first at rest) and then a passing raft bend what grows there
BENDS = [0, 1, 0, -1, 2, -2, 1]
LIGHT = np.array([0.92, 0.92, 0.9])
SHADE = np.array([0.7, 0.8, 0.78])
# half way to the shore: how much of the mist lies over it, and what the game's strip has of it: (piece, left,
# the row its foot is on)
MIST, WIDE = 0.42, 880
STUMPS = [
    (4, 96, 170), (0, 150, 169), (6, 236, 170), (2, 300, 171), (1, 420, 170), (3, 474, 169), (9, 560, 171),
    (7, 612, 170), (5, 700, 170), (8, 770, 169), (1, 822, 170),
]
BEDS = [(15, 30, 178), (10, 84, 177), (17, 186, 180), (11, 266, 179), (19, 346, 178), (15, 505, 180), (12, 566, 178), (14, 660, 179), (17, 740, 180)]


def bent(part, reach):
    # its foot stays, and the higher a row the further it goes
    rows, columns = part.shape[:2]
    sheet = np.zeros((rows, columns + 6, 4), int)
    for y in range(rows):
        over = 3 + round(reach * ((rows - y) / rows) ** 1.5)
        sheet[y, over : over + columns] = part[y]

    return sheet


def growing(sheet):
    lit = lambda part: graded(part, lambda values: values * LIGHT)
    names = {'reeds-0': 2, 'reeds-1': 3, 'lotus-1': 5, 'lotus-2': 4, 'lotus-3': 6}
    for name, index in names.items():
        for frame, reach in enumerate(BENDS):
            saved(bent(lit(sheet[index]), reach), f'{GAME}/dress/crossing-{name}-{frame}.png')

    saved(lit(smaller(sheet[0], 0.86)), f'{GAME}/dress/crossing-naga.png')
    for group in range(6):
        saved(graded(sheet[7 + group], lambda values: values * SHADE), f'{GAME}/fx/crossing-new-pads-{group}.png')


def misty(part, foot):
    # the mist is as light as the open water of the finished screen at its foot
    water = np.median(picture('lake-a')[foot - 8, 279:296], axis=0)

    return graded(part, lambda values: values * (1 - MIST) + water * MIST)


def half_way(sheet):
    strip = np.zeros((216, WIDE, 4), int)
    water = np.median(picture('lake-a')[:, 279:296], axis=1)
    for index, left, foot in STUMPS + BEDS:
        part = misty(smaller(sheet[index], 0.82), foot)
        rows, columns = part.shape[:2]
        solid = part[..., 3] > 0
        strip[foot - rows : foot, left : left + columns][solid] = part[solid]
        for y in range(min(rows // 2, 12)):
            under, shown = part[rows - 1 - y].copy(), solid[rows - 1 - y]
            under[:, :3] = under[:, :3] * 0.4 + water[foot + y] * 0.6
            strip[foot + y, left : left + columns][shown] = under[shown]

    saved(strip, f'{GAME}/crossing-mid.png')


def on_stone(sheet):
    sizes = {'gourd': (0, 0.6), 'offering': (2, 0.66), 'mats': (3, 0.68), 'coil': (4, 0.6), 'fern': (6, 0.8), 'grass': (7, 0.8),
             'leaves': (9, 0.7)}
    for name, (index, share) in sizes.items():
        saved(graded(cooled(smaller(sheet[index], share)), lambda values: values * LIGHT), f'{GAME}/dress/crossing-{name}.png')


def main():
    parts = lambda name: [part for _, _, part in pieces(name)]
    growing(parts('grows-h'))
    half_way(parts('mid-h'))
    on_stone(parts('quay-h'))


if __name__ == '__main__':
    main()
