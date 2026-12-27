"""What moves on the Laterite Road: the flames of the eight candles in the hollow
(`road/painted-candle-flames-0..3`), those of the kiln's mouth (`road/painted-kiln-fire-0..5`) and its smoke
(`road/painted-kiln-smoke-0..17`).

    ~/flux3-env/bin/python pk_road_painted_air.py
"""
import numpy as np
from PIL import Image

from pk_road_painted_own import own
from pk_sheet import OUT
from pk_wall_painted_cut import LUMA, flip, keyed, lay_on, solid
from pk_wall_painted_lay import SIDES
from pk_wall_painted_save import save
from pk_wall_painted_stones import moved

# the painted flames in the scene: the first column of each and their rows, each so wide; as much red over blue is flame, and so
# light is its middle
FLAMES, FLAME_ROWS, FLAME_WIDE, FIRE, WHITE = (6, 14, 21, 29, 36, 44, 51, 58), (168, 174), 6, 70, 150
# in each picture every candle has the flame of the candle so many further on
TURNS = (0, 3, 6, 1)

# the low fires of the game's own blaze: which one, the first column of what the mouth shows, and whether it is turned over; its last
# row over the black line under it. The mouth is so wide and high
BLAZE, BLAZES, BLAZE_WIDE, BLAZE_FOOT = 'blaze', ((0, 11, False), (5, 6, False), (0, 34, True), (5, 28, False), (0, 11, True), (5, 28, True)), 80, 61
MOUTH_WIDE, MOUTH_HIGH = 24, 15

# the puffs in their sheet, small to large; how many pictures there are, how many puffs are in the air, how far one rises and drifts
# from one to the next, and after how many of those it is a larger one
PUFFS, PICTURES, IN_THE_AIR, RISES, DRIFTS, LARGER = ((115, 151, 131, 165), (139, 151, 163, 169), (171, 151, 207, 175)), 18, 4, 1.0, 0.55, (9, 26)
SKY_WIDE, SKY_HIGH, NECK = 84, 78, (74, 83)
# greyer than the cloud behind it: what is in the shade of the puff itself, so far to its left and under it, and the rest of it
SHADE, LIT, UNDER_IT = (178, 164, 138), (212, 197, 166), ((2, 3), (4, 5), (5, 7))
# from which age on a puff wastes away at its edges, and by how much it has at the end
THINS, LAST, WASTED = 34, IN_THE_AIR * PICTURES, 6


def painted_flame(column):
    """One flame, and how far from the column its middle is."""
    top, foot = FLAME_ROWS
    art = own('road-bridge')[top:foot, column:column + FLAME_WIDE]
    lit = (art[..., 0] - art[..., 2] > FIRE) & (art @ LUMA > FIRE) | (art @ LUMA > WHITE)
    columns = np.flatnonzero(lit.any(0))

    return np.dstack([art, lit * 255.0])[:, columns[0]:columns[-1] + 1], (columns[0] + columns[-1]) / 2


def candle_flames(turn):
    """Each flame over the wick of its candle."""
    top, foot = FLAME_ROWS
    on = np.zeros((foot - top, FLAMES[-1] + FLAME_WIDE, 4))
    for i, column in enumerate(FLAMES):
        _, middle = painted_flame(column)
        flame, _ = painted_flame(FLAMES[(i + turn) % len(FLAMES)])
        lay_on(on, flip(flame) if (i + turn) % 2 and turn else flame, int(column + middle - (flame.shape[1] - 1) / 2 + 0.5), 0)

    return on


def kiln_fire(which, left, turned):
    sheet = np.array(Image.open(OUT.parents[1] / 'sprites' / 'fx' / f'{BLAZE}.png').convert('RGBA')).astype(float)
    first = which * BLAZE_WIDE + left
    fire = sheet[BLAZE_FOOT - MOUTH_HIGH:BLAZE_FOOT, first:first + MOUTH_WIDE]

    return flip(fire) if turned else fire


def puff_at(age):
    """The puff that is so old: lit from the right, and thinner the older it is."""
    size = sum(age >= after for after in LARGER)
    on = solid(np.pad(keyed('road-way-parts', PUFFS[size]), ((WASTED, WASTED), (WASTED, WASTED), (0, 0))))
    left, down = UNDER_IT[size]
    out = np.where((on & moved(on, (-down, left)))[..., None], np.array((*LIT, 255.0)), np.array((*SHADE, 255.0)))
    gone = round(np.interp(age, (THINS, LAST), (0, WASTED)))
    left_of_it = np.all([on, *[moved(on, (gone * down, gone * right)) for down, right in SIDES]], 0)

    return out * left_of_it[..., None]


def smoke(picture):
    """Each puff rises whole out of the neck, and the next one is right behind it."""
    on = np.zeros((SKY_HIGH, SKY_WIDE, 4))
    for i in reversed(range(IN_THE_AIR)):
        age = picture + i * PICTURES
        puff = puff_at(age)
        column, foot = NECK[0] - round(age * DRIFTS), NECK[1] - round(age * RISES)
        rows = puff[max(0, len(puff) - foot):]
        lay_on(on, rows, column - puff.shape[1] // 2, max(0, foot - len(puff)))

    return on


if __name__ == '__main__':
    for i, turn in enumerate(TURNS):
        save(f'painted-candle-flames-{i}', candle_flames(turn), 24, 'road')
    for i, one in enumerate(BLAZES):
        save(f'painted-kiln-fire-{i}', kiln_fire(*one), 40, 'road')
    for i in range(PICTURES):
        save(f'painted-kiln-smoke-{i}', smoke(i), 24, 'road')
