"""What moves on the chimney's wall: torches, the niche's candles, the thread of water down the slate."""
import numpy as np
from PIL import Image

from pb_art import BACKDROPS
from pb_kit_cave_matter import line, noise, ramp
from pb_rides_draw import GOLD, coloured, stamp

WATER = ramp('#2c5560', '#3f7f86', '#69aeac', '#a8dace', '#eefaf0')
FLICKER = (('..', '.w', 'wy', 'yo'), ('.w', '.w', 'wy', '.o'), ('..', 'w.', 'wy', 'oy'), ('..', '..', 'yw', 'yo'))
CANDLES = ((4, 9), (8, 12), (21, 11), (25, 9), (16, 13))


def sheet(name):
    return np.asarray(Image.open(BACKDROPS / f'fx/{name}.png').convert('RGBA'))


def torches():
    """The stream's torch, burning upright: six frames."""
    body, flames = sheet('fire-torch'), sheet('flame-torch')
    out = []
    for frame in range(6):
        picture = np.zeros((44, 22, 4), np.uint8)
        stamp(picture, body[8:], 5, 10)
        flame = flames[:36, frame * 36:(frame + 1) * 36]
        rows, columns = np.nonzero(flame[..., 3])
        stamp(picture, flame[:rows.max() + 1, 7:29], 0, 17 - rows.max())
        out.append(picture)

    return out


def candles():
    """Only the flames of the niche: each a few pixels, never two alike."""
    inks = {'w': GOLD[4], 'y': GOLD[3], 'o': GOLD[2]}
    out = []
    for frame in range(4):
        picture = np.zeros((18, 30, 4), np.uint8)
        for number, (x, row) in enumerate(CANDLES):
            for down, letters in enumerate(FLICKER[(frame + number * 3) % 4]):
                for right, letter in enumerate(letters):
                    if letter in inks:
                        picture[row - 4 + down, x + right] = (*inks[letter].astype(int), 255)
        out.append(picture)

    return out


def trickle(tall=236, wide=20):
    """Water finding its way down the rock: one thread, a second beside it now and then, bright where it
    catches the torch, and running."""
    way = line(tall, 40, 5) * 5 + line(tall, 11, 6) * 1.6
    shine = noise((64, tall), (64, 9), 7)[:, 0]
    out = []
    for frame in range(4):
        tones = np.full((tall, wide), np.nan)
        for row in range(tall):
            at, running = int(round(wide / 2 + way[row])), shine[(row - frame * 5) % tall]
            tones[row, at:at + 2] = 1.6 + running * 1.9 + np.array((0.8, -0.2))
            if line_two(row):
                tones[row, at + 3] = 1.0 + shine[(row * 2 - frame * 7) % tall] * 1.4
        out.append(coloured(tones, WATER))

    return out


def line_two(row):
    return 40 < row < 96 or 150 < row < 214
