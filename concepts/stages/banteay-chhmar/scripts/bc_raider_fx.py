"""The Crate Bearer's two effect strips: his sack of stone turning over, and his crate coming apart
in planks and straw.

    ~/flux3-env/bin/python bc_raider_fx.py
"""
from pathlib import Path

import numpy as np
from PIL import Image

from bc_raider_crate import STRAW, crate, sack

FX = Path(__file__).resolve().parents[4] / 'apps/web/games/steel-and-dust-2/assets/sprites/fx'
SACK = (24, 24)
BURST = (112, 80)
FLOOR = 76
# the pieces the crate breaks into: (left, top, right, bottom) of the whole crate's picture, how
# fast each flies (across, up), and how many quarter turns it makes a frame
PIECES = [((0, 0, 11, 13), (-5.0, 7.0), 1), ((11, 0, 24, 11), (4.0, 8.0), 3),
          ((0, 13, 9, 27), (-7.0, 3.0), 3), ((9, 11, 24, 24), (7.0, 4.0), 1),
          ((0, 27, 13, 44), (-3.0, 1.0), 0), ((13, 24, 24, 44), (5.0, 0.0), 0),
          ((9, 13, 15, 27), (1.0, 10.0), 1)]
GRAVITY = 4.6
FRAMES = 8


def whole_crate():
    return Image.fromarray(crate((24, 44), (11, 22), 0, 2))


def flown(start, speed, frame, height):
    """Where a piece is on `frame`, and whether it has come to rest on the floor."""
    x, y = start
    vx, vy = speed
    for step in range(frame):
        x += vx
        y -= vy - GRAVITY * step
        if y >= FLOOR - height:
            return x, FLOOR - height, step

    return x, y, None


def broken_off(source, box, seed):
    """One piece of the crate with ragged edges where it split from the rest."""
    random = np.random.default_rng(seed)
    pixels = np.array(source.crop(box))
    high, wide = pixels.shape[:2]
    rows, columns = np.indices((high, wide))
    left, right = random.integers(0, 4, high)[rows], random.integers(0, 4, high)[rows]
    top, bottom = random.integers(0, 4, wide)[columns], random.integers(0, 4, wide)[columns]
    pixels[(columns < left) | (columns >= wide - right) | (rows < top) | (rows >= high - bottom)] = 0

    return Image.fromarray(pixels)


def thinned(piece, share):
    """The piece with more and more of its pixels gone, in a chequer."""
    pixels = np.array(piece)
    rows, columns = np.indices(pixels.shape[:2])
    if share >= 1:
        pixels[(rows + columns) % 2 == 0, 3] = 0

    return Image.fromarray(pixels)


def straw(out, frame):
    random = np.random.default_rng(7)
    for place in range(34):
        angle = random.uniform(0, np.pi * 2)
        speed = random.uniform(2.5, 8.0)
        x = 56 + np.cos(angle) * speed * frame * (1 - frame * 0.04)
        y = min(38 - abs(np.sin(angle)) * speed * frame + 0.9 * frame * frame, FLOOR - 1)
        if frame < 6 or place % 2:
            dx, dy = (2, 0) if place % 3 else (1, 1)
            for step in range(2):
                spot = (int(x + dx * step / 2), int(y + dy * step))
                if 0 <= spot[0] < BURST[0] and 0 <= spot[1] < BURST[1]:
                    out.putpixel(spot, (*STRAW[place % 2], 255))


def burst_frame(frame):
    out = Image.new('RGBA', BURST)
    source = whole_crate()
    for place, (box, speed, turns) in enumerate(PIECES):
        piece = broken_off(source, box, place)
        start = (56 - 12 + box[0], 38 - 22 + box[1])
        x, y, landed = flown(start, speed, frame, piece.height)
        quarter = (turns * (landed if landed is not None else frame)) % 4
        piece = piece.rotate(90 * quarter, expand=True)
        y = min(y, FLOOR - piece.height)
        piece = thinned(piece, 1 if frame >= 6 else 0)
        left = int(min(max(x, 0), BURST[0] - piece.width))
        out.alpha_composite(piece, (left, int(max(y, 0))))
    straw(out, frame)

    return out


def strip(frames, size):
    out = Image.new('RGBA', (size[0] * len(frames), size[1]))
    for place, frame in enumerate(frames):
        out.paste(frame, (place * size[0], 0))

    return out


def main():
    sacks = [Image.fromarray(sack(SACK, (12, 12), turn)) for turn in (0, 90, 180, 270)]
    strip(sacks, SACK).save(FX / 'bcSack.png', optimize=True)
    strip([burst_frame(frame) for frame in range(FRAMES)], BURST).save(FX / 'bcCrateBurst.png', optimize=True)


if __name__ == '__main__':
    main()
