"""The spirit house of the Dry Forest and its two rows of candles, every flame alive by itself: it stands, stretches,
leans over, sheds its tip and sinks, never in step with the one beside it.

    dress/fo-spirit-house-0..7.png   the foot of its post two rows over the shade it stands in

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_vigil.py
"""
import numpy as np

from sp_lamps import EMBER, FLAME, HEART, spirit_house
from sp_zone_forest_ink import saved

INKS = {'e': EMBER, 'f': FLAME, 'h': HEART}
STANDING = ['  e  ', '  f  ', ' efe ', ' fhf ', ' fhf ', '  h  ']
STRETCHED = ['  e  ', '  e  ', '  f  ', ' efe ', ' fhf ', ' fhf ', ' fhf ', '  h  ']
RIGHT = ['    e', '   f ', '  efe', '  fhf', ' fhf ', ' fhf ', '  h  ']
LEFT = [row[::-1] for row in RIGHT]
SHED = ['  e  ', '     ', '     ', '  e  ', ' efe ', ' fhf ', ' fhf ', '  h  ']
SUNK = ['  e  ', ' fff ', ' fhf ', '  h  ']
ACTS = [
    [STANDING, STRETCHED, SHED, SUNK, STANDING, RIGHT, STANDING, LEFT],
    [SUNK, STANDING, LEFT, STANDING, STRETCHED, STRETCHED, SHED, STANDING],
    [RIGHT, STRETCHED, STANDING, SUNK, STANDING, STRETCHED, SHED, STANDING],
]
BEATS = 8
# the rows over the house its pictures have always had
OVER = 5


def flame(array, x, wick, shape):
    for row, line in enumerate(reversed(shape)):
        for column, ink in enumerate(line):
            if ink != ' ':
                array[wick - row, x + column - 2] = (*INKS[ink], 255)


def vigil(beat):
    base, wicks = spirit_house()
    array = np.pad(np.asarray(base), ((OVER, 0), (0, 0), (0, 0))).astype(np.uint8)
    for number, (x, wick) in enumerate(wicks):
        acts = ACTS[number % len(ACTS)]
        flame(array, x, wick + OVER, acts[(beat + number * 3) % BEATS])

    return array


if __name__ == '__main__':
    for beat in range(BEATS):
        saved(vigil(beat), f'dress/fo-spirit-house-{beat}.png')
