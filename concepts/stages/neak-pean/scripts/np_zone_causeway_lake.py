"""The one thing that stirs the wide lake behind the Drowned Causeway: the ring of a fish that has come up to
breathe (`cw-rise`).
Run: PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_causeway_lake.py"""
import numpy as np
from PIL import Image

from np_art import save

# no paler than the glints of the lake's own plate
CREAM, PALE = (188, 203, 180), (164, 194, 178)
# how far out the ring is in each picture, and how much of it shows: it comes softly and goes softly
SPREAD, SHOWN = (0.3, 0.5, 0.68, 0.85), (0.5, 0.72, 0.5, 0.26)


def rise(frame):
    """A ring that widens on still water, seen from far off: two broken level strokes and its ends."""
    out = np.zeros((9, 34, 4), np.uint8)
    share = SPREAD[frame]
    half, tall = 3 + share * 12, 1 + share * 2.6
    for step in range(60):
        if step % 10 < share * 6:
            continue

        turn = step / 60 * 2 * np.pi
        x, row = round(17 + np.cos(turn) * half), round(4 + np.sin(turn) * tall)
        out[row, x] = (*(CREAM if row <= 4 else PALE), round(255 * SHOWN[frame]))

    return Image.fromarray(out)


if __name__ == '__main__':
    for number in range(len(SPREAD)):
        save(rise(number), f'dress/cw-rise-{number}.png')
