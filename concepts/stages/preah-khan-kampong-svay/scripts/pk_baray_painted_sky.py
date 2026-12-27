"""The afternoon over the Dry Baray (`baray/afternoon`): the sky and the sun of `baray-lake`, whose left edge meets its right one.

    ~/flux3-env/bin/python pk_baray_painted_sky.py
"""
import numpy as np

from pk_baray_painted_tones import kept, whole
from pk_wall_painted_cut import painting
from pk_wall_painted_tones import calmed

LAKE = 'baray-lake'
# the plate, and the column of it the painting begins on: its sun is then on column 404, 280 of the screen as the zone starts
SIZE, FIRST = (580, 216), 150
# the far trees begin here; under them the plate is never seen, and the sky's last row goes on
TREES = 118
# a pixel of the open sky is no farther than this from the middle colour of its row
GRAIN, CLOUDLESS = 7, 0.3
# the open sky goes down through tones that lie so far apart, summed over the three channels. The painting's own fine grain,
# made so much stronger, says where one gives way to the next: in one colour a row the sky was a stack of ruled bands
APART, STRONGER = 24, 2
# the sun's middle in the painting, and how far its last ring reaches
SUN, RINGS = (253.5, 73), 28
COLOURS = 72


def middles(art):
    """The colour of the open sky in each row over the trees."""
    out = np.zeros((TREES, 3))
    for row, line in enumerate(art[:TREES]):
        for column in (0, 1):
            near = np.abs(line - np.median(line, 0)).max(-1) < GRAIN * (2 - column)
            if near.mean() > CLOUDLESS:
                line = line[near]
        out[row] = np.median(line, 0)

    return out


def calm(art):
    """The open sky in few tones that meet in broken lines: clouds and sun stay as they are."""
    middle, out = middles(art), art.copy()
    rows, columns = np.mgrid[:TREES, :art.shape[1]]
    away = art[:TREES] - middle[:, None]
    sky = (np.hypot(columns - SUN[0], rows - SUN[1]) > RINGS) & (np.abs(away).max(-1) < GRAIN)

    down = np.r_[0, np.abs(np.diff(middle, axis=0)).sum(1).cumsum()]
    steps = np.arange(0, down[-1] + APART, APART)
    tones = np.stack([np.interp(steps, down, middle[:, channel]) for channel in range(3)], -1).round()
    grained = middle[:, None] + away * STRONGER
    number = ((grained[:, :, None] - tones) ** 2).sum(-1).argmin(-1)
    out[:TREES][sky] = tones[calmed(number, sky)][sky]

    return out


def sky():
    art = calm(painting(LAKE))
    art[TREES:] = art[TREES - 1]
    wide, high = SIZE

    return whole(art[:high, (np.arange(wide) - FIRST) % art.shape[1]])


if __name__ == '__main__':
    kept('afternoon', sky(), COLOURS, rounds=0)
