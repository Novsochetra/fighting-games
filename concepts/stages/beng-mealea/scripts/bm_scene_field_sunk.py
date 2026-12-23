"""The water the old court sank into, as it moves: its bright line where it meets the stones, slow bands under that, the
noon broken up in it under the shaft that falls there. Six frames, laid over the still water of the ground's body."""
import numpy as np

from bm_scene_field_bed import RAMPS
from bm_scene_field_body import body
from bm_scene_field_tones import picture

BEATS = 6
WATER = RAMPS['water']
# what is painted of it, (left, top, right, foot) in the zone, and each light that falls on it: (its middle, how far it
# spreads, how much of it there is)
SUNK = {'field-sunk': ('pit', (808, 204, 1010, 216), [(842, 9, 0.7), (989, 15, 1)])}
# what stands over it and is seen in it, broken up: (its left side, how wide, how far down, its step)
SEEN = [(816, 7, 8, 3), (846, 6, 7, 3), (984, 9, 10, 5), (938, 20, 4, 3), (957, 7, 9, 3)]


def bands(column, row, turn):
    """Paler lines that lie on it, longer and further apart the nearer they are."""
    wave = np.sin(column / 7 + turn) + np.sin(column / 17 - turn) + 0.6 * np.sin(column / 3.1 + turn * 2)

    return (row > 1) & (np.abs((row * 2.2 + wave) % 7 - 2) < 0.7) & (np.sin(column / 11 + row * 1.9) > -0.2)


def glints(column, row, lights, beat):
    """Short dashes of day that come and go, most of them in the middle of each light."""
    out = np.zeros(column.shape, bool)
    for middle, wide, much in lights:
        random = np.random.default_rng(int(middle))
        for i in range(round(16 * much)):
            x, y = middle + random.normal(0, wide * 0.5), int(random.integers(0, 11))
            long = 5 - abs((beat + i * 2) % BEATS - 3) * 2 + y // 4
            out |= (row == y) & (column >= x - long / 2) & (column < x + long / 2)

    return out


def mirrored(tone, column, row, turn):
    """Each thing's own column of it, drawn out and pulled apart by the waves the further down it is."""
    for left, wide, deep, step in SEEN:
        shift = np.round((0.5 + row * 0.2) * np.sin(row * 1.5 + turn + left))
        there = (column >= left + shift) & (column < left + wide + shift - row // 4) & (row > 0) & (row <= deep)
        tone[there & ((row * 2 + left) % 5 > 1)] = step

    return tone


def surface(name, beat):
    stretch, (left, top, right, foot), lights = SUNK[name]
    bed = body(stretch)
    column, row = bed.grid()
    column, row = column.astype(float), row - top
    turn = beat * 2 * np.pi / BEATS

    tone = np.full(column.shape, np.nan)
    tone[bands(column, row, turn)] = 3
    mirrored(tone, column, row, turn)
    near = np.min([np.abs(column - middle) / wide for middle, wide, _ in lights], 0)
    tone[(row == 0) & (np.sin(column / 4 + turn) + np.sin(column / 9 - turn) > -0.2)] = 4
    tone[(row == 0) & (near < 1.3) & (np.sin(column / 3 - turn) > -0.2)] = 6
    dash = glints(column, row, lights, beat)
    tone[dash] = np.where(row < 5, 7, 6)[dash]

    seen = ~np.isnan(tone) & bed.of('water') & (row >= 0)
    rgb = WATER[np.nan_to_num(tone).astype(int)]
    whole = picture(rgb, seen)

    return whole.crop((left - bed.at[0], top - bed.at[1], right - bed.at[0], foot - bed.at[1]))


SUNKEN = {f'{name}-{beat}': lambda name=name, beat=beat: surface(name, beat) for name in SUNK for beat in range(BEATS)}
