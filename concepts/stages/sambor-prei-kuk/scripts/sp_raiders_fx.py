"""What the three raiders throw: a tumbling brick and its burst, the hauler's rope and hook. Drawn at
the sheets' own pixel size."""
import numpy as np

from sp_raiders_cell import stamp, turned_whole
from sp_raiders_palette import sheet_of
from sp_raiders_props import baked_brick, grapple

CHIP = [(238, 140, 66), (226, 104, 40), (150, 52, 30), (96, 32, 28)]
DUST = [(244, 206, 156), (222, 164, 108), (182, 118, 76)]


def strip_of(frames):
    return sheet_of({'': frames})


def brick_strip():
    """four quarter-steps of a tumble: half a turn, which looks like a whole one"""
    frames = []
    for turn in (24, 69, 114, 159):
        frame = np.zeros((20, 20, 4))
        stamp(frame, turned_whole(baked_brick(), turn), (10, 10))
        frames.append(frame)

    return strip_of(frames)


def puff(frame, lumps):
    """one bank of dust out of several lumps, pale along its top and brown at its foot"""
    ys, xs = np.mgrid[0:frame.shape[0], 0:frame.shape[1]]
    dust = np.zeros(xs.shape, bool)
    for x, y, radius in lumps:
        dust |= (xs - x) ** 2 + (ys - y) ** 2 <= radius * radius

    over = np.zeros(xs.shape, int)
    for step in range(1, 7):
        above = np.zeros_like(dust)
        above[step:] = dust[:-step]
        over += above & dust

    for depth, colour in ((0, DUST[0]), (2, DUST[1]), (5, DUST[2])):
        frame[dust & (over >= depth)] = (*colour, 255)


def chip(frame, at, wide, tall):
    x, y = round(at[0]), round(at[1])
    for dy in range(tall):
        for dx in range(wide):
            if 0 <= y + dy < frame.shape[0] and 0 <= x + dx < frame.shape[1]:
                shade = 0 if dy == 0 else 2 if dy == tall - 1 or dx == wide - 1 else 1
                frame[y + dy, x + dx] = (*CHIP[shade], 255)


# each chip's way out: across and up a tick, its size
CHIPS = [(-1.9, 2.0, 5, 4), (1.7, 2.3, 5, 3), (-0.7, 2.9, 4, 3), (0.8, 3.0, 3, 3), (-2.7, 1.2, 3, 2), (2.7, 1.4, 3, 3),
         (0.2, 2.2, 2, 2), (-1.4, 3.3, 2, 2), (2.1, 3.1, 2, 2)]
PUFFS = [(-9, 4), (-4, 6), (2, 5), (7, 6), (12, 3), (-13, 2.6)]


def burst_strip(width=56, height=36, floor=35):
    frames = []
    for i in range(6):
        frame = np.zeros((height, width, 4))
        age = i * 3 + 1.5
        swelling = [(across, size * (0.7 + 0.16 * i) - max(0, i - 2) * 1.7) for across, size in PUFFS]
        puff(frame, [(width / 2 + across * (0.6 + 0.24 * i), floor - swell * 0.5, swell) for across, swell in swelling
                     if swell > 0.8])

        for across, up, wide, tall in CHIPS:
            y = floor - tall + 1 - (up * age - 0.13 * age * age)
            if i < 4 or (wide > 3 and i < 5):
                chip(frame, (width / 2 + across * age - wide / 2, min(y, floor - tall + 1)), wide, tall)

        frames.append(frame)

    return strip_of(frames)


def rope_strip(width=48, height=12):
    frame = np.zeros((height, width, 4))
    for x in range(width):
        twist = x % 4
        frame[5, x] = (*((236, 190, 118) if twist in (1, 2) else (206, 150, 84)), 255)
        frame[6, x] = (*((150, 98, 56) if twist in (0, 1) else (112, 70, 44)), 255)

    return frame


def grapple_strip(width=24, height=20):
    frame = np.zeros((height, width, 4))
    grapple(frame, (3, 9), 0)

    return frame


FX = {'brick': brick_strip, 'brickShards': burst_strip, 'rope': rope_strip, 'grapple': grapple_strip}
