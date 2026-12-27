"""The water that stands in the arch of the Garuda Court's terrace (`court/terrace-water-0` to `-3`): the moat's own near water with all its
torn strokes, under the crown what it shows of dark stones, and before that the evening's light as it falls through the arch under the
serpent. Its rows rock a pixel to and fro.

    ~/flux3-env/bin/python pk_court_painted_terrace_water.py
"""
import numpy as np
from PIL import Image

from pk_court_painted_cut import screen
from pk_court_painted_save import kept
from pk_court_painted_terrace import picture as terrace
from pk_court_painted_way import FIRST
from pk_moat_painted_keep import MOAT
from pk_wall_painted_cut import lay_on, solid

# the offsets and the rows it fills, and the first row of the moat's near water on the screen
ACROSS, DOWN, WATER_ROW = (-138, -70), (171, 216), 172
# the first column of the near water that lies in it: strokes of every length, none cut by the arch on both sides
WAY = 60
# of what the moat shows of the serpent's bridge: its box, and the offset and the row it lies at here. Dark stones, then the light
GLASS = (((88, 0, 152, 20), -136, 171), ((57, 0, 84, 28), -117, 188))
# how the rows rock: a pixel at most, so many rows to a wave
TURNS, WAVE = 4, 11


def painted(name):
    return np.array(Image.open(MOAT / f'{name}.png').convert('RGBA')).astype(float)


def still_water():
    """A column wider on each side than what it fills, as it rocks."""
    left, past = ACROSS
    near = painted('water-near')[:DOWN[1] - WATER_ROW, WAY - 1:WAY + past - left + 1]
    near = np.vstack([*[near[:1]] * (WATER_ROW - DOWN[0]), near])
    glass = painted('serpent-glass')
    for (x0, y0, x1, y1), offset, row in GLASS:
        lay_on(near, glass[y0:y1, x0:x1], offset - left + 1, row - DOWN[0])

    return near


def rocked(water, turn):
    out = np.empty_like(water)
    for row in range(len(water)):
        out[row] = np.roll(water[row], round(np.sin(2 * np.pi * (turn / TURNS + row / WAVE))), 0)

    return out[:, 1:-1]


def picture(water, turn):
    on = lay_on(screen(), rocked(water, turn), FIRST + ACROSS[0], DOWN[0])
    # the game lays what moves over what stands still, so the water is no wider than the arch
    on[solid(terrace())] = 0

    return on


if __name__ == '__main__':
    water = still_water()
    for turn in range(TURNS):
        kept(f'terrace-water-{turn}', picture(water, turn), 48, anchor='left', first=FIRST)
