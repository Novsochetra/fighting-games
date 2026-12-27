"""Where the last water's two sheets meet: the near one's upper edge is broken by its own strokes (`baray/pool-painted`), what the
isle gives back goes on over it (`baray/isle-glass`), and a buffalo stands far off in it before the isle (`baray/buffalo-far`): the
road's own beast with its wide horns, a tone nearer to the haze, with strokes of the paintings at its legs and for its likeness.

    ~/flux3-env/bin/python pk_baray_painted_shallows.py
"""
import numpy as np
from PIL import Image

from pk_baray_painted_isle import BOX, SCENE
from pk_baray_painted_laps import MIDDLE, SURFACE, WAYS, laps
from pk_baray_painted_tones import kept, whole
from pk_baray_painted_water import HIGH, LAKE, LAST, NEAR, POOL_ROW, SHINE, STROKES, near, resting, strokes, toned, water
from pk_sheet import ROOT
from pk_wall_painted_cut import LUMA, lay_on, painting, solid

# the near water reaches up in the shape of a painted stroke, or the far one down: the row, and the row and the first column of
# the stroke whose shape it is
UP = ((173, 188, 164), (173, 193, 78), (173, 196, 16), (173, 201, 99), (173, 207, 41), (173, 207, 183), (172, 197, 48), (172, 180, 201),
      (172, 189, 139), (172, 202, 24))
DOWN = ((174, 179, 59), (174, 193, 118), (174, 196, 174), (174, 201, 196), (174, 199, 0), (175, 207, 126), (175, 180, 156), (175, 180, 9))
# the wall's likeness on the near water: the row, the row of the far one that comes again on it, and how many of ten strokes stay
CARRIED = ((174, 172, 8), (175, 170, 7), (176, 173, 5), (178, 168, 4), (179, 166, 3), (181, 171, 3), (184, 165, 2))
LIKE, STEP, PAST = 12, 9, 321
OLD = ROOT / 'concepts/stages/preah-khan-kampong-svay/build/rework/old/baray'
# the beast: its frames one after another, the light of the haze and how much of it, its picture's width, its first column there
# and the row under its feet; and the strokes of the scene that are its likeness
BEAST, FRAMES, HAZE, SHARE = 'buffalo-standing', (0, 0, 6, 0, 2, 0, 4, 5), (214, 166, 112), 0.2
WIDE, LEFT, FEET, DARK = 72, 0, 166, (200, 174, 226, 184)
# so many rows of its legs are under the water; and what laps round the two pairs of them: which way, and the column of its middle
UNDER, LAPS = 4, ((0, 23), (1, 43))


def runs(row):
    """The strokes of one painted row: from where a colour begins to where it ends."""
    edges = np.flatnonzero(np.abs(np.diff(row @ LUMA)) > STEP) + 1

    return zip([0, *edges], [*edges, len(row)])


def pool():
    """The near water in one colour a row; its upper edge is no line."""
    still = near()[0]
    numbers = strokes(toned(painting(LAKE)[POOL_ROW:HIGH, STROKES[0]:STROKES[1]], POOL_ROW, SHINE), POOL_ROW, 6)
    for reach, alpha in ((UP, 255.0), (DOWN, 0.0)):
        for row, at, column in reach:
            shape = (numbers == numbers[at - POOL_ROW, column]).any(0)
            still[row, shape] = (*water(np.array([row]))[0], alpha)

    return still * solid(still)[..., None]


def carried():
    """Strokes of what the isle gives back on the far water, once more on the near one, fewer the further down."""
    first = BOX[0]
    on = np.zeros((HIGH, PAST - first, 4))
    for row, source, stay in CARRIED:
        art = painting(SCENE)[source, first:PAST]
        away = art - water(np.array([source]))[0]
        for number, (left, past) in enumerate(runs(art)):
            if (number * 7 + row * 3) % 10 < stay and np.abs(away[left:past].mean(0)).max() > LIKE:
                on[row, left:past] = np.column_stack([water(np.array([row]))[0] + away[left:past], np.full(past - left, 255.0)])

    return np.clip(on, 0, 255)


def glass():
    """What the isle gives back on the near water: painted strokes, clear between them."""
    first = BOX[0]
    art = whole(painting(SCENE)[NEAR:LAST, first:PAST])
    sun = (art[..., :3] @ LUMA > 128) & (np.abs(np.arange(first, PAST) - 249) < 34)
    dark = art[..., :3] @ LUMA < water(np.arange(NEAR, LAST))[:, None] @ LUMA - 14
    warm = art[..., 0] - art[..., 1] > 22
    art[~((dark | warm & (np.arange(first, PAST) > 270)) & ~sun)] = 0
    on = carried()

    return lay_on(on, art, 0, NEAR)


def beast(number):
    """The buffalo in the water: no pixel of it is moved, and what is under the water is cut."""
    art = np.array(Image.open(OLD / f'{BEAST}-{number}.png').convert('RGBA')).astype(float)
    art[..., :3] += (np.array(HAZE) - art[..., :3]) * SHARE
    on = np.zeros((HIGH, WIDE, 4))
    art = art[:len(art) - UNDER, :WIDE]
    lay_on(on, art, LEFT, FEET - len(art) + 1)
    x0, y0, x1, y1 = DARK
    likeness = whole(painting(SCENE)[y0:y1, x0:x1])
    likeness[likeness[..., :3] @ LUMA > water(np.arange(y0, y1))[:, None] @ LUMA - 14] = 0
    lay_on(on, likeness, LEFT + 17, FEET + 1)
    for way, middle in LAPS:
        lay_on(on, laps(WAYS[(way + (number > 0)) % len(WAYS)], FEET), LEFT + middle - MIDDLE, FEET + 1 - SURFACE)

    return on * solid(on)[..., None]


if __name__ == '__main__':
    kept('pool-painted', pool())
    kept('isle-glass', glass(), 20, rounds=0)
    frames = np.concatenate([beast(number) for number in FRAMES], 1)
    kept('buffalo-far', resting(kept('buffalo-far-frames', frames), len(FRAMES)))
