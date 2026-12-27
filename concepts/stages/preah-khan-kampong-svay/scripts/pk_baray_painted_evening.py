"""The later hours of the sky over the Dry Baray: the plate of `pk_baray_painted_sky.py`, cloud for cloud, in the light before the
face tower (`baray/afternoon-late`), and the same once the sun has gone down behind that tower (`baray/afternoon-sunless`).

    ~/flux3-env/bin/python pk_baray_painted_evening.py
"""
import numpy as np

from pk_baray_painted_sky import COLOURS, FIRST, RINGS, SUN, sky
from pk_baray_painted_tones import graded, kept

# what a tone of the afternoon becomes: the open sky from its top to the horizon, the clouds and their lit edges, the sun
LATE = (('#8fa79e', '#788579'), ('#a4b09b', '#8b8b74'), ('#beb994', '#a98f68'), ('#d4bb8c', '#c2905c'), ('#efc48c', '#df9b5d'),
        ('#fecd8f', '#f0a55f'), ('#e3c496', '#c99a68'), ('#f3d3a0', '#e0a76c'), ('#fdefbe', '#ffdf9c'))
# the open sky so many columns left of the sun has its rows and no cloud in them
CLEAR = 86


def late():
    return graded(sky(), LATE)


def sunless(plate):
    """Where the sun stood, the open sky of the same rows."""
    rows, columns = np.mgrid[:plate.shape[0], :plate.shape[1]]
    hidden = np.hypot(columns - SUN[0] - FIRST, rows - SUN[1]) <= RINGS + 1
    out = plate.copy()
    out[hidden] = np.roll(plate, CLEAR, 1)[hidden]

    return out


if __name__ == '__main__':
    plate = late()
    kept('afternoon-late', plate, COLOURS, rounds=0)
    kept('afternoon-sunless', sunless(plate), COLOURS, rounds=0)
