"""Small pieces that keep the Dig from saying one thing twice (22-sambor-prei-kuk-dig-dress.js):

dress/dig-pyramid      the bricks waiting for the hoist, in the hoist bay's shade, so a raider before them stands out
dress/dig-pediment     the store's pediment a step cooler behind its lantern
dress/dig-shore-b      the shore of the drift leaning the other way
dress/dig-niche        a niche that broke open, no lamp in it: a stone carved with one leaf
dress/dig-ledge        two bricks left standing out of a broken face, for one candle
dress/dig-drain-b      a square drain of laterite, half closed by what fell in it
dress/dig-embers-0..3  the low fire under the raiders' pot
decks/sp-dig-slab-48   a slab in the roots, in the Dig's own earth tones

~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_dig_small.py [name ...]
"""
import os
import sys

import numpy as np
from PIL import Image

from sp_zone_dig_draw import ART, SHADE, lay, log, save
from sp_zone_dig_openings import drain, niche, shelf
from sp_zone_dig_pieces import wedge

EMBER = [(70, 30, 26), (156, 58, 30), (226, 110, 38), (255, 190, 92)]
BOARD = [(40, 34, 36), (74, 58, 46), (100, 76, 56), (128, 98, 70)]


def load(relative):
    return np.asarray(Image.open(os.path.join(ART, f'{relative}.png')).convert('RGBA')).astype(float)


def cooled(values, light, share):
    """Darker, and that much of the way to the bay's blue-teal shade, most at its right and its foot."""
    out = values.copy()
    height, width = out.shape[:2]
    away = (np.arange(width)[None] / width * 0.6 + np.arange(height)[:, None] / height * 0.4)[..., None]
    part = np.round(share * (0.5 + away) * 8) / 8
    out[..., :3] = out[..., :3] * light * (1 - part) + np.array((34, 50, 58)) * part

    return out


def shore():
    random = np.random.default_rng(77)
    canvas = np.zeros((48, 40, 4))
    for i, (tall, drop) in enumerate(((30, 3), (27, 0), (33, 1), (22, 4), (29, 2))):
        board = np.zeros((tall, 4, 4))
        board[..., :3], board[..., 3] = BOARD[1 + i % 2], 255
        board[:, 0, :3], board[:, -1, :3], board[-1, :, :3] = BOARD[3], BOARD[0], BOARD[0]
        board[int(random.integers(6, tall - 6)):, 2, :3] = BOARD[0]
        lay(canvas, board, (drop, 2 + i * 4))

    for right, angle, length in ((38, 54, 45), (33, 66, 36)):
        pole = lit_from_left(log(length, 6, angle, random)[0])
        lay(canvas, pole, (canvas.shape[0] - pole.shape[0] + 1, right - pole.shape[1]))

    wedge(canvas[:, ::-1], (47, 2))

    return canvas


def lit_from_left(pole):
    """A log mirrored keeps its light: its bark is turned over, not its lit side."""
    out = pole[:, ::-1].copy()
    for y in range(out.shape[0]):
        solid = np.flatnonzero(out[y, :, 3])
        if len(solid) > 3:
            out[y, solid[:2], :3] = BOARD[3]
            out[y, solid[-1], :3] = BOARD[0]
            out[y, solid[-2], :3] = BOARD[1]

    return out


def ember(frame):
    """A bed of coals, one brighter after another, and a tongue that licks the pot now and then."""
    out = np.zeros((9, 18, 4))
    random = np.random.default_rng(5)
    for x in range(1, 17):
        top = 6 + (abs(x - 8) > 5) + (x % 5 == 0)
        for y in range(top, 9):
            step = 1 + (int(random.integers(0, 6)) + frame) % 4 // 2 + (y == top and abs(x - 8) < 5)
            out[y, x] = (*EMBER[min(3, step if y < 8 else 0)], 255)

    for x, tall in (((7, 3), (10, 2)), ((8, 4),), ((6, 2), (9, 3)), ((10, 4), (7, 1)))[frame]:
        for i in range(tall):
            out[5 - i, x] = (*EMBER[3 if i == 0 else 2], 255)
            if i < tall - 1:
                out[5 - i, x + 1] = (*EMBER[2 if i == 0 else 1], 255)

    return out


def slab():
    values = load('decks/sp-hung-slab-48')
    grey = values[..., :3] @ (0.3, 0.59, 0.11)
    lit = np.clip(grey / 200, 0, 1)[..., None]
    values[..., :3] = values[..., :3] * (0.5 + 0.12 * lit) * np.array([1.04, 0.94, 0.82]) + SHADE * 0.16

    return values


PIECES = {
    'dress/dig-pyramid': lambda: cooled(load('dress/brick-pyramid'), 0.74, 0.3),
    'dress/dig-pediment': lambda: cooled(load('dress/di-pediment'), 0.82, 0.26),
    'dress/dig-shore-b': shore,
    'dress/dig-niche': niche,
    'dress/dig-ledge': shelf,
    'dress/dig-drain-b': drain,
    **{f'dress/dig-embers-{i}': lambda i=i: ember(i) for i in range(4)},
    'decks/sp-dig-slab-48': slab,
}

if __name__ == '__main__':
    for name in sys.argv[1:] or PIECES:
        save(PIECES[name](), name)
