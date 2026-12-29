"""The light of the stream, drawn in code on whole pixels: the round holes the fires cut in its dark
(`light-hole`, white, one row a size, three frames of flicker), the amber light on what is near a fire
(`fire-glow`), and the hairs of wind and dust it blows (`stream-gust`, from the painting `fx-gust`).

    ~/flux3-env/bin/python pb_stream_light.py [trial folder]
"""
import sys

import numpy as np
from PIL import Image

from pb_art import painting, save

BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 + 1 / 32
CELL = 144
ROUNDS = (40, 28)


def around(cell, squash=1.0):
    ys, xs = np.mgrid[0:cell, 0:cell]
    middle = cell / 2 - 0.5

    return np.hypot(xs - middle, (ys - middle) / squash), BAYER[ys % 4, xs % 4]


def hole(radius, frame):
    """Clear inside its round, then three broad steps out, each worn into the next by a dither."""
    away, grain = around(CELL)
    share = (away - radius - frame) / 26
    level = np.clip(np.floor(share * 3 + grain * 0.4 + 0.3), 0, 3)
    alpha = np.array([255, 172, 86, 0])[level.astype(int)]

    return np.dstack([np.full((CELL, CELL, 3), 255), alpha]).astype(np.uint8)


def glow(radius, frame):
    away, grain = around(CELL)
    share = away / (radius * 1.3 + frame * 2)
    level = np.clip(np.floor((1 - share) * 4 + grain * 0.36 + 0.2), 0, 4).astype(int)
    colours = np.array([(0, 0, 0, 0), (120, 52, 14, 90), (150, 70, 20, 130), (190, 98, 32, 160), (226, 138, 58, 190)])

    return colours[level].astype(np.uint8)


def rows_of(draw):
    return Image.fromarray(np.vstack([np.hstack([draw(radius, frame) for frame in range(3)]) for radius in ROUNDS]))


HAIR = [(196, 206, 200), (214, 206, 178), (232, 222, 192)]


def gust():
    """Three hairs of the painting, long, middling and short, and a row of dust, 96 px each."""
    light = np.asarray(painting('fx-gust', keyed=False).convert('RGB')).astype(float).max(axis=2)
    out = np.zeros((4 * 4, 96, 4), np.uint8)
    for line, (row, end, length) in enumerate(((54, 154, 92), (30, 114, 66), (60, 50, 44))):
        rows = light[row - 2:row + 3, max(0, end - length):end]
        hair = rows[rows.sum(axis=1).argmax()]
        for i, value in enumerate(hair):
            # the hair flies left, bright head first, so the painting's is laid the other way round
            x = len(hair) - 1 - i
            alpha = int(np.clip((value - 26) * 1.15, 0, 210)) // 42 * 42
            if alpha:
                out[line * 4 + 1, x] = (*HAIR[min(2, alpha // 84)], alpha)

    rng = np.random.default_rng(7)
    for _ in range(26):
        x, y = rng.integers(0, 95), rng.integers(12, 16)
        out[y, x:x + rng.integers(1, 3)] = (*HAIR[int(rng.integers(2))], int(rng.choice([110, 160, 210])))

    return Image.fromarray(out)


if __name__ == '__main__':
    for name, made in {'light-hole': lambda: rows_of(hole), 'fire-glow': lambda: rows_of(glow), 'stream-gust': gust}.items():
        picture = made()
        print(save(picture, f'{sys.argv[1]}/{name}.png' if len(sys.argv) > 1 else f'fx/{name}.png'), picture.size)
