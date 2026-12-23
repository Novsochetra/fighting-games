"""Flames, each a loop of eight: a clay lamp's and a candle's drawn by hand, the camp fire out of
tongues that lick up past each other and let go of their tips."""
import numpy as np

from bm_fx_splash import tones_of
from bm_fx_tools import painted
from bm_inks import FLAME

# a digit is a step of FLAME; the wick is under the middle of the last row
CANDLE = (
    '..2..|..4..|.45..|.466.|.565.|..4..',
    '.2...|.3...|.45..|.366.|.565.|..4..',
    '.....|..2..|..4..|.365.|.565.|..4..',
    '.....|...3.|..54.|.465.|.565.|..4..',
    '...2.|..3..|..54.|.465.|.565.|..4..',
    '..2..|..3..|..4..|.365.|.565.|..4..',
)
LAMP = (
    '...2...|...3...|..43...|..454..|.34553.|.35664.|.25663.|..454..',
    '..2....|...3...|..44...|..454..|.24553.|.35663.|.24664.|..454..',
    '.......|..2....|..34...|..454..|.3555..|.35664.|.24663.|..454..',
    '..2....|.......|..34...|..453..|.3455..|.35664.|.35662.|..454..',
    '.......|....2..|...3...|..4543.|..5554.|.36653.|.35663.|..454..',
    '....2..|....3..|...44..|..454..|..5553.|.36653.|.36642.|..454..',
    '....2..|...3...|...44..|..3543.|.25553.|.36654.|.35653.|..454..',
    '...2...|...33..|...43..|..354..|.34554.|.36653.|.25663.|..454..',
)
FIRE = (25, 31)
# (place across, how tall, how wide, its beat) of each tongue
TONGUES = ((-6.2, 11, 3.2, 0.55), (6.2, 13, 3.2, 0.15), (-3.2, 18, 4, 0.8), (3.4, 17, 4, 0.35), (0, 24, 4.6, 0))
# how much of each tongue a step of the ramp fills, from the red rim to the pale heart
SHELLS = ((2, 1), (3, 0.84), (4, 0.66), (5, 0.48), (6, 0.27))


def tongue(place, tall, wide, beat, turn):
    """Whether each pixel lies in one tongue: round at its foot, drawn to a tip that swings."""
    x = np.arange(FIRE[0])[None] - (FIRE[0] - 1) / 2
    up = FIRE[1] - 2 - np.arange(FIRE[1])[:, None]
    wave = 2 * np.pi * (turn + beat)
    high = tall * (0.82 + 0.18 * np.sin(wave))
    share = np.clip(up / high, 0, 1)
    middle = place * (1 - 0.35 * share) + 3.1 * share ** 1.3 * np.sin(share * 4.4 - wave)
    half = wide * (0.52 + 1.75 * share) * (1 - share) ** 0.9
    # a tip lets go: its neck pinches shut for a part of the loop
    neck = np.clip(1 - np.abs(share - 0.7) / 0.08, 0, 1) * np.clip(np.sin(wave - 1.2) * 1.8, 0, 1)

    return (up >= 0) & (share < 1) & (np.abs(x - middle) <= half * (1 - neck))


def fire(count=8):
    """Every shell is the same tongues made smaller, so the colours lie inside each other like the
    painted flames' do."""
    frames = []
    for i in range(count):
        tones = np.full((FIRE[1], FIRE[0]), np.nan)
        for tone, share in SHELLS:
            for place, tall, wide, beat in TONGUES:
                spread = place * (0.4 + 0.6 * share)
                tones[tongue(spread, tall * share, wide * (0.25 + 0.75 * share), beat, i / count)] = tone

        frames.append(sparked(tones, i / count))

    return frames


def sparked(tones, turn):
    for spark, (left, first) in enumerate(((6, 0.1), (17, 0.5), (11, 0.8))):
        rise = (turn + first) % 1
        row, column = round(17 - 16 * rise), round(left + 2 * np.sin(rise * 7 + spark))
        if rise < 0.92 and np.isnan(tones[row, column]):
            tones[row, column] = 4 - 2 * (rise > 0.6)

    return tones


def grids(drawings):
    return [painted(tones_of(drawing.replace('|', '\n')), FLAME) for drawing in drawings]


def pictures():
    return {
        'flame-candle': grids(CANDLE),
        'flame-lamp': grids(LAMP),
        'flame-fire': [painted(tones, FLAME) for tones in fire()],
    }
