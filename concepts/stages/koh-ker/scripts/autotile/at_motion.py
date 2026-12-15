"""Frames for what moves at the Lower Tiers' walk line (quality round 3, fix 4), in dress/:

- `derrick-0..2`: the crane yard's derrick, its hook rope swung a pixel each way at its foot and
  its lantern's glass brighter and dimmer (frames 0, 1, 0, 2);
- `tr-hangtuft-0..2`: the hanging grass under a lip, swung a pixel each way at its tips;
- `tr-vine-0..2` (10 x 30, new): a vine hung from the tunnel's roof slab, swinging;
- `grit-0..5` and `grit-none` (6 x 36, new): grit trickling from a scaffold deck, then a pause.

    python3 at_motion.py   (reads derrick and tr-hangtuft from git HEAD)
"""
import random

import numpy as np
from PIL import Image

from at_dress import DRESS, committed

VINE_DARK, VINE_MID, VINE_LIGHT = (38, 62, 40), (70, 104, 56), (118, 150, 76)
GRIT = ((150, 120, 84), (196, 166, 118))


def swung(piece, shift, top=0):
    # each row slid sideways by its share of `shift`, nothing at `top`, all of it at the foot
    out = np.zeros_like(piece)
    height = piece.shape[0]
    for y in range(height):
        dx = int(round(shift * max(0, y - top) / max(1, height - 1 - top)))
        out[y] = np.roll(piece[y], dx, axis=0)
        if dx > 0:
            out[y, :dx] = 0
        elif dx < 0:
            out[y, dx:] = 0

    return out


def save(piece, name):
    Image.fromarray(piece, 'RGBA').save(DRESS / f'{name}.png', optimize=True)


def derrick_frames():
    # the rope hangs from the pulley at the left (columns 0-14, rows 30 down); the lantern's glass
    # is its warm light pixels near (114, 55)
    base = committed(DRESS / 'derrick.png')
    for frame, (shift, glow) in enumerate(((0, 1.0), (1, 1.15), (-1, 0.88))):
        out = base.copy()
        out[30:, :15] = swung(base[30:, :15], shift)
        glass = out[40:70, 104:124].astype(np.float64)
        warm = (glass[..., 0] > 170) & (glass[..., 1] > 130) & (glass[..., 3] > 0)
        glass[warm, :3] = np.clip(glass[warm, :3] * glow, 0, 255)
        out[40:70, 104:124] = glass.astype(np.uint8)
        save(out, f'derrick-{frame}')


def hangtuft_frames():
    base = committed(DRESS / 'tr-hangtuft.png')
    for frame, shift in enumerate((0, 1, -1)):
        save(swung(base, shift, top=2), f'tr-hangtuft-{frame}')


def vine(chooser):
    out = np.zeros((30, 10, 4), dtype=np.uint8)
    for start, length in ((3, 29), (6, 22), (1, 17)):
        x = start
        for y in range(length):
            out[y, x] = [*(VINE_LIGHT if y % 6 == 0 else VINE_MID), 255]
            out[y, min(9, x + 1)] = [*VINE_DARK, 255]
            if y % 4 == 3 and chooser.random() < 0.6:
                leaf = x - 1 if chooser.random() < 0.5 else x + 2
                out[y, max(0, min(9, leaf))] = [*VINE_LIGHT, 255]
            if chooser.random() < 0.15:
                x = max(0, min(8, x + chooser.choice((-1, 1))))

    return out


def vine_frames():
    base = vine(random.Random(3))
    for frame, shift in enumerate((0, 2, -2)):
        save(swung(base, shift, top=1), f'tr-vine-{frame}')


def grit_frames():
    chooser = random.Random(9)
    grains = [(chooser.randrange(0, 6), chooser.randrange(0, 12), chooser.randrange(2)) for _ in range(5)]
    for frame in range(6):
        out = np.zeros((36, 6, 4), dtype=np.uint8)
        for x, start, tone in grains:
            y = start + frame * 5
            if y < 36:
                out[y, x] = [*GRIT[tone], 255]
        save(out, f'grit-{frame}')
    save(np.zeros((36, 6, 4), dtype=np.uint8), 'grit-none')


if __name__ == '__main__':
    derrick_frames()
    hangtuft_frames()
    vine_frames()
    grit_frames()
    print('drawn derrick-0..2 tr-hangtuft-0..2 tr-vine-0..2 grit-0..5 grit-none')
