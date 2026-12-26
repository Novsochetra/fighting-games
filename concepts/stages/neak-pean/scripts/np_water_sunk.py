"""Bubbles rising under the clear water of every zone, as pieces of dressing: a zone sets them out by
name (src/data/backdrops/neak-pean-drowned.js). What else lies and grows on the floor is painted
(np_small_bed.py).

    dress/np-bubbles-0..7      a string of bubbles rising from the floor to the line
"""
import numpy as np
from PIL import Image

from np_art import save

AIR = [(166, 196, 176), (118, 154, 138), (82, 118, 108)]


def dot(canvas, x, y, tone):
    if 0 <= y < canvas.shape[0] and 0 <= x < canvas.shape[1]:
        canvas[int(y), int(x)] = (*tone, 255)


def bubbles(frame, height=36, count=5):
    """They wobble up, grow a little and are gone at the line; the string joins up over 8 frames."""
    canvas = np.zeros((height, 9, 4), np.uint8)
    for i in range(count):
        share = ((i + frame / 8) / count) % 1
        x, y = round(4 + 2.2 * np.sin(share * 9 + i)), round((height - 1) * (1 - share))
        dot(canvas, x, y, AIR[0])
        if share > 0.45:
            for across, down, tone in ((1, 0, AIR[1]), (0, 1, AIR[1]), (1, 1, AIR[2])):
                dot(canvas, x + across, y + down, tone)

    return Image.fromarray(canvas)


def keep():
    for frame in range(8):
        save(bubbles(frame), f'dress/np-bubbles-{frame}.png')


if __name__ == '__main__':
    keep()
