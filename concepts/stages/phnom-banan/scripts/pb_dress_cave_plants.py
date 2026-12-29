"""Ferns, grass in the joints of the paving and hanging roots, drawn leaf by leaf."""
import numpy as np

from pb_dress_cave_draw import dot
from pb_dress_cave_tools import canvas

COLOURS = {'f': (36, 74, 52), 'g': (70, 120, 60), 'G': (136, 170, 74), 'R': (132, 102, 76),
           'q': (88, 66, 52), 'S': (182, 152, 112)}


def blade(out, foot, tip, colours):
    """A frond arching from the foot, its leaflets long near the stem's base and short at its tip."""
    (x0, y0), (x1, y1) = foot, tip
    side = 1 if x1 >= x0 else -1
    for step in range(20):
        share = step / 19
        x = int(round(x0 + (x1 - x0) * share))
        y = int(round(y0 + (y1 - y0) * np.sin(share * np.pi / 2)))
        dot(out, x, y, COLOURS[colours[0]])
        if step % 2 == 0 and step > 2:
            reach = int(round((1 - share) * 3 + 1))
            for far in range(1, reach + 1):
                dot(out, x + side * (far // 2), y + far, COLOURS[colours[1]])
                dot(out, x + side * far, y - far // 2, COLOURS[colours[0]])


def fern(width, height, sway):
    out = canvas(width, height)
    middle, foot = width // 2, height - 1
    for x, y, colours in ((2, height * 0.55, 'ff'), (width - 3, height * 0.6, 'ff'),
                          (1, height * 0.3, 'gf'), (width - 2, height * 0.25, 'gf'),
                          (width * 0.24, 1, 'Gg'), (width * 0.72, 2, 'Gg'), (middle - 1, 0, 'Gg')):
        blade(out, (middle, foot), (int(x) + sway, int(y)), colours)

    return out


def tuft(height, sway, seed):
    out = canvas(height + 8, height)
    rng = np.random.default_rng(seed)
    for index in range(height + 4):
        x = 4 + int(rng.integers(0, height))
        tall = int(rng.integers(max(2, height // 3), height + 1))
        lean = int(rng.integers(-3, 4))
        for step in range(tall):
            share = step / max(tall - 1, 1)
            at = x + int(round((lean + sway * share) * share))
            dot(out, at, height - 1 - step, COLOURS['G' if share > 0.6 else 'g' if index % 2 else 'f'])

    return out


def strand(out, start, length, rng):
    x, y = float(start[0]), start[1]
    for step in range(length):
        x = float(np.clip(x + rng.uniform(-0.6, 0.6), 2, out.width - 4))
        share = step / length
        dot(out, int(x), y + step, COLOURS['S' if step % 9 < 2 else 'R'])
        if share < 0.7:
            dot(out, int(x) + 1, y + step, COLOURS['q'])
        if share < 0.25:
            dot(out, int(x) - 1, y + step, COLOURS['R'])
        if step % 11 == 6 and share < 0.8:
            side = 1 if rng.random() < 0.5 else -1
            for far in range(1, int(rng.integers(3, 6))):
                dot(out, int(x) + side * far, y + step + far, COLOURS['q'])


def root(length, seed):
    out = canvas(20, length)
    rng = np.random.default_rng(seed)
    for start, share in ((9, 1.0), (4, 0.6), (15, 0.75)):
        strand(out, (start, 0), int(length * share), rng)

    return out
