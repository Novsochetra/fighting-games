"""The last water of the lake: the far one round the isle with what the isle gives back in it (`baray/far-water`), the strokes of
light on the near one the bull wades (`baray/pool-strokes`), and the sun's path over both (`baray/sun-path`, `baray/sun-path-near`).
All of them are the painted ones, moved a pixel or two from frame to frame. Where the two waters meet: `pk_baray_painted_shallows.py`.

    ~/flux3-env/bin/python pk_baray_painted_water.py
"""
from functools import cache

import numpy as np

from pk_baray_painted_isle import BOX, FOOT, MOVED, SCENE, WIDE
from pk_baray_painted_tones import ink, kept, whole
from pk_wall_painted_cut import LUMA, painting
from pk_wall_painted_stones import parts

LAKE, HIGH = 'baray-lake', 216
FRAMES = 4
# the rows of the far water; the near one lies over the last of them
SHALLOWS, LAST_FAR = 148, 182
# where each stroke of light stands in the four frames
SWINGS = ((0, 1, 1, 0), (0, 0, -1, -1), (0, 1, 2, 1), (0, -1, -1, 0), (0, 0, 1, 1))
# rows and colours the water goes through from its far shore to the screen's foot, as the scene has it
DEPTHS = ((148, '#918963'), (158, '#7f7957'), (166, '#747052'), (176, '#6f7052'), (190, '#666a4e'), (202, '#5c6048'), (216, '#535842'))

# the open water left of the isle in the scene: its columns, and the first row with nothing but water on it
OPEN, CALM = (106, 184), 162
# the isle's own water in the scene: down to the row the mud at its right begins on, and to the last row the near water shows
BANK, NEAR, LAST = 169, 174, 189
# of the strokes on the near water, how much more of their light they keep
SHINE = 1.25
POOL_ROW, STROKES = 174, (70, 280)
# the column of the scene under its sun, and how far its path may reach to both sides
SUN, ROOM = 249, 30


def water(rows):
    """The colour of each row."""
    at = [row for row, _ in DEPTHS]

    return np.stack([np.interp(rows, at, [ink(code)[channel] for _, code in DEPTHS]) for channel in range(3)], -1).round()


def toned(art, first, shine=1.0):
    """Painted water in the colour of the row it lies on: only what differs from the middle of its own row is kept."""
    usual = np.median(art[..., :3], 1, keepdims=True)
    away = art[..., :3] - usual
    away[np.abs(away).max(-1) < 7] = 0
    out = whole(art)
    out[..., :3] = np.clip(water(np.arange(first, first + len(art)))[:, None] + away * shine, 0, 255)

    return out


@cache
def open_water():
    """The far water with nothing in it."""
    return toned(painting(SCENE)[CALM:CALM + LAST_FAR - SHALLOWS, slice(*OPEN)], SHALLOWS)


@cache
def far():
    """The water behind the bank, from the mud's far edge down."""
    scene, on = painting(SCENE), np.zeros((HIGH, WIDE, 4))
    x0, x1 = OPEN
    for start, piece in ((0, open_water()[:, ::-1]), (1, open_water())):
        for column in range(start * (x1 - x0), WIDE, 2 * (x1 - x0)):
            wide = min(x1 - x0, WIDE - column)
            on[SHALLOWS:LAST_FAR, column:column + wide] = piece[:, :wide]

    first, past = 181, BOX[2]
    isles = whole(scene[FOOT:LAST, first:past])
    side = np.arange(first, past) > 312
    isles[np.arange(FOOT, LAST)[:, None] >= np.where(side, BANK, LAST)] = 0
    isles[NEAR - FOOT:] = 0
    mine = isles[..., 3] > 0
    on[FOOT:LAST, first + MOVED:past + MOVED][mine] = isles[mine]

    return on


def strokes(art, first, least):
    """The lighter and the darker strokes alone, each with a number."""
    away = np.abs(art[..., :3] - water(np.arange(first, first + len(art)))[:, None]).max(-1)

    return parts(away > least)


def moving(art, numbers, swings=SWINGS):
    """The strokes in four frames side by side."""
    high, wide = numbers.shape
    out = np.zeros((high, wide * FRAMES, 4))
    for number in np.unique(numbers[numbers > 0]):
        rows, columns = np.nonzero(numbers == number)
        swing = swings[(rows[0] * 7 + columns.min()) % len(swings)]
        for frame, step in enumerate(swing):
            to = np.clip(columns + step, 0, wide - 1) + frame * wide
            out[rows, to] = art[rows, columns]

    return out


def near():
    """The near water in one colour a row, and its strokes in their frames."""
    art = toned(painting(LAKE)[POOL_ROW:HIGH, STROKES[0]:STROKES[1]], POOL_ROW, SHINE)
    still = np.zeros((HIGH, art.shape[1], 4))
    still[POOL_ROW:] = whole(np.repeat(water(np.arange(POOL_ROW, HIGH))[:, None], art.shape[1], 1))

    return still, moving(art, strokes(art, POOL_ROW, 6))


def path(first, past, reach):
    """The sun's own strokes between two rows of the scene, in their frames."""
    x0, x1 = SUN - ROOM, SUN + ROOM
    art = whole(painting(SCENE)[first:past, x0:x1])
    lit = (art[..., :3] @ LUMA > 128) & (art[..., 0] - art[..., 2] > 40) & (np.abs(np.arange(-ROOM, ROOM)) <= reach)
    art[~lit] = 0

    return moving(art, parts(lit), ((0, 1, 0, -1), (0, -1, 0, 1), (0, 1, 1, 0), (0, 0, -1, -1)))


def resting(sheet, count=FRAMES):
    """What stands still in all the frames: the layer the frames are laid over."""
    frames = np.split(sheet, count, 1)
    out = frames[0].copy()
    out[~np.all([(frame == frames[0]).all(-1) for frame in frames], 0)] = 0

    return out


if __name__ == '__main__':
    kept('far-water', far(), 44, rounds=0)
    kept('pool-strokes', near()[1], 20, rounds=0)
    for name, sheet in (('sun-path', path(160, NEAR, 17)), ('sun-path-near', path(NEAR, 206, 27))):
        kept(name, resting(kept(f'{name}-frames', sheet, 12, rounds=0)))
