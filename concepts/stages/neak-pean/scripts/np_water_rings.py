"""Still water touched: every ring round a post, a leg or a drop, and a flame's light broken on it. A few
pixels each, no whiter than the water's own sky, open on one side and never the same twice.

    dress/ed-leg-ring-0..5  26 x 5    dress/cw-ripple-0..5  44 x 9    dress/pool-rings-0..7  69 x 5
    dress/ed-ring-0..5      33 x 7    fx/air-ring-0..3      29 x 5    fx/ring-0..3           42 x 7
    fx/air-shine-0..3       26 x 14   dress/ed-shine-0..3   30 x 16

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_water_rings.py
"""
import numpy as np

from np_art import save
from np_water_tools import picture, wavy

NEAR, FAR_SIDE = (186, 206, 178), (128, 164, 146)
AMBER = (212, 152, 84)


def arcs(out, middle, reach, strength, gaps):
    """One ring, seen nearly edge on: its near side lighter, its far side only hinted at."""
    x, row = middle
    half, tall = reach
    torn = wavy((1, 90), 7, 1, gaps)[0]
    for i in range(360):
        turn = i * np.pi / 180
        near = np.sin(turn) > 0.2
        if torn[i // 4] < (-0.1 if near else 0.35):
            continue

        place = round(row + tall * np.sin(turn)), round(x + half * np.cos(turn))
        if 0 <= place[0] < out.shape[0] and 0 <= place[1] < out.shape[1]:
            out[place] = (*(NEAR if near else FAR_SIDE), 255 * strength * (1 if near else 0.7))


def spreading(size, frame, frames, first, last, row=None):
    """A ring that goes out from where something touched the water, thinner the wider it is; `row` is the
    waterline's, the middle one where none is given."""
    out = np.zeros((*size[::-1], 4))
    share = frame / frames
    half = first + (last - first) * share
    middle = (size[1] - 1) / 2 if row is None else row
    arcs(out, ((size[0] - 1) / 2, middle), (half, min(1 + 2 * share, (size[1] - 1) / 2)),
         0.75 * (1 - share) ** 0.8, 300 + size[0])

    return picture(out)


def resting(size, frame, frames, half):
    """The water at a leg that has stood in it for years: a stroke or two that comes and goes."""
    out = np.zeros((*size[::-1], 4))
    swing = 0.5 - 0.5 * np.cos(2 * np.pi * frame / frames)
    arcs(out, ((size[0] - 1) / 2, 2), (half + swing * 2, 1.4), 0.32 + 0.22 * swing, 320 + frame // 2)

    return picture(out)


def flame_on_water(size, frame):
    """Short strokes under a flame, more of them near it, none under another in a comb."""
    width, height = size
    rng = np.random.default_rng(90 + frame)
    out = np.zeros((height, width, 4))
    row, aside = 0, 0
    while row < height - 1:
        down = row / height
        long = int(rng.integers(2, 4 + round(6 * (1 - down))))
        aside = int(np.clip(aside + rng.integers(-3, 4), -4, 4))
        left = (width - long) // 2 + aside
        out[row, left : left + long] = (*AMBER, 255 * (0.62 - 0.45 * down))
        row += int(rng.choice([1, 2, 2, 3]))

    return picture(out)


def build():
    out = {f'dress/ed-leg-ring-{i}': resting((26, 5), i, 6, 8) for i in range(6)}
    out |= {f'dress/ed-ring-{i}': spreading((33, 7), i, 6, 3, 15) for i in range(6)}
    out |= {f'dress/cw-ripple-{i}': spreading((44, 9), i, 6, 9, 20) for i in range(6)}
    out |= {f'dress/pool-rings-{i}': spreading((69, 5), i, 8, 10, 32) for i in range(8)}
    out |= {f'fx/air-ring-{i}': spreading((29, 5), i, 4, 4, 14) for i in range(4)}
    out |= {f'fx/ring-{i}': spreading((42, 7), i, 4, 4, 20, row=1.4) for i in range(4)}
    out |= {f'fx/air-shine-{i}': flame_on_water((26, 14), i) for i in range(4)}

    return out | {f'dress/ed-shine-{i}': flame_on_water((30, 16), i) for i in range(4)}


def keep():
    for name, made in build().items():
        save(made, f'{name}.png')


if __name__ == '__main__':
    keep()
