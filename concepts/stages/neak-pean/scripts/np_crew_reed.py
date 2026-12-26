"""The three reeds a diver breathes through on this road (assets/sprites/fx/npReed.png, a pixel to a world pixel): the broken
stalks of `chatgpt/rework/np-reed-tell.png`, the bent one, the one with a dry blade, and the bent one again, taller and turned
round, cut plainly by the owner's Pixelize and off at the water; only their light is this road's. Round them lie the ring and the bubbles of `reedTell.png`,
in this road's jade.

    ~/flux3-env/bin/python concepts/stages/neak-pean/scripts/np_crew_reed.py [--look <picture>]
"""
import sys

import numpy as np
from PIL import Image

from np_art import GAME, graded
from np_fit import onto
from np_prow_cut import Pose, cut

OUT = GAME / 'sprites/fx/npReed.png'
WATER = GAME / 'sprites/fx/reedTell.png'
CELL = (40, 36)
BEATS = 8
WATER_ROW = 29
MIDDLE = 20

STEP = 18
# each stalk's box in the painting, how much of it stands over the water, the column of the cut that
# stands in the middle of its frame, and whether it is turned round
BENT, BLADED = (680, 340, 880, 930), (1050, 230, 1330, 930)
REEDS = [(BENT, 17, 2, False), (BLADED, 27, 11, False), (BENT, 22, 6, True)]
# it goes down a pixel as he draws breath
BREATH = (0, 0, 1, 0)

# wet, and in the shade of the bank: its edge a dark teal, never black
LIGHT = {'multiply': (0.78, 0.84, 0.74), 'saturation': 0.95}
TONES = np.array([[28, 42, 38], [66, 58, 40], [98, 84, 54], [124, 108, 68], [154, 134, 86], [192, 168, 118]], float)
# the four tones of the old strip's water
RINGS = np.array([[158, 154, 138], [182, 181, 168], [206, 207, 196], [238, 234, 216]])
JADE = np.array([128, 168, 150])


def stalk(place, box, turned):
    reed, *_ = cut(Pose('np-reed-tell', box, STEP, (box[0], None)), f'reed{place}')
    reed = onto(graded(reed, **LIGHT), TONES)
    pixels = np.asarray(reed.crop(reed.getbbox()))

    return turned_round(pixels) if turned else pixels


def turned_round(pixels):
    """The other way round, its light still from the left: each run of a row keeps its own order."""
    out = pixels[:, ::-1].copy()
    for row in out:
        edges = np.flatnonzero(np.diff(np.pad(row[:, 3] > 0, 1).astype(int)))
        for start, end in zip(edges[::2], edges[1::2]):
            row[start:end] = row[start:end][::-1].copy()

    return out


def rings(frame):
    """The water of the old strip without its yellow reed, on this one's water row."""
    pixels = np.pad(frame, ((CELL[1] - len(frame), 0), (0, 0), (0, 0)))
    rgb = pixels[..., :3].astype(int)
    is_water = (rgb[..., None, :] == RINGS).all(-1).any(-1)
    pixels[~is_water] = 0
    bare = ~np.convolve(is_water[WATER_ROW - 1], np.ones(3), 'same').astype(bool)
    pixels[WATER_ROW, bare & (np.abs(np.arange(CELL[0]) - MIDDLE) > 5)] = 0
    is_water = pixels[..., 3] > 0
    pixels[is_water, :3] = (rgb[is_water] * 0.3 + JADE * 0.62).astype(np.uint8)

    return pixels


def laid(under, over, top, left):
    rows, columns = np.nonzero(over[..., 3])
    seen = (rows + top >= 0) & (rows + top < under.shape[0])
    under[rows[seen] + top, columns[seen] + left] = over[rows[seen], columns[seen]]


def main():
    strip = np.asarray(Image.open(WATER).convert('RGBA'))
    width, height = CELL
    frames = []
    for place, (box, stands, column, turned) in enumerate(REEDS):
        reed = stalk(place, box, turned)
        for beat in range(BEATS):
            water = rings(strip[:, beat * width:(beat + 1) * width])
            frame = np.zeros((height, width, 4), np.uint8)
            laid(frame, reed, WATER_ROW + 1 - stands + BREATH[beat % len(BREATH)], MIDDLE - column)
            frame[WATER_ROW + 1:] = 0
            laid(frame, water, 0, 0)
            frames.append(frame)

    out = sys.argv[-1] if '--look' in sys.argv else OUT
    Image.fromarray(np.concatenate(frames, axis=1)).save(out, optimize=True)
    print(OUT.name, f'{len(frames)} frames of {width} x {height}')


if __name__ == '__main__':
    main()
