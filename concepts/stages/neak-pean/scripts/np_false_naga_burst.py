"""The plates and cables that fly out of a break in its body, `fx/falseNagaBurst.png`: the last four steps of `x-burst.png`,
as its first two are a flat star (the fire is np_false_naga_fire.py). The painter's own pixels are 4 of
the painting wide, each is one of the sheet, and FINE of those are one of the 384 by 216 screen. The middle
of a frame is the spot that breaks. Its thin smoke was painted over the pink: that is taken out of it again.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_false_naga_burst.py
"""
import numpy as np

from np_art import GAME
from np_false_naga_colours import in_colours, indexed, painted_colours
from np_false_naga_cut import opened, read

NAME = 'x-burst'
OUT = GAME / 'sprites/fx/falseNagaBurst.png'
ACROSS, DOWN = 3, 2
FIRST = 2
CELL = 4
SIDE = 120
COLOURS = 30
# a spark is a few pixels and stays
CRUMB = 3


def without_pink(rgb, solid):
    """What lets the pink through is as dark as it was before it."""
    red, green, blue = (rgb[..., channel] for channel in range(3))
    pink = np.minimum(red - green, blue - green) / 255
    through = solid & (pink > 0.08)
    out = rgb.astype(float)
    out[through] -= pink[through][:, None] * np.array([255, 0, 255])
    out[through] /= 1 - pink[through][:, None]

    return np.where(through[..., None], np.clip(out, 0, 255), rgb).astype(int)


def main():
    rgb, solid = opened(NAME)
    rgb = without_pink(rgb, solid)
    colours = painted_colours([(rgb, solid)], COLOURS)
    index = in_colours(rgb, solid, colours)
    tall, wide = (side // count for side, count in zip(index.shape, (DOWN, ACROSS)))
    out = np.zeros((SIDE, SIDE * (ACROSS * DOWN - FIRST)), int)
    for step in range(FIRST, ACROSS * DOWN):
        row, column = divmod(step, ACROSS)
        third = index[row * tall:(row + 1) * tall, column * wide:(column + 1) * wide]
        edge = (wide - SIDE * CELL) // 2
        if (third > 0).sum() != (third[edge:-edge, edge:-edge] > 0).sum():
            raise SystemExit(f'step {step} is wider than its frame')

        frame = read(third[edge:-edge, edge:-edge], colours, CELL, (0, 0), CRUMB)
        out[:, (step - FIRST) * SIDE:(step - FIRST + 1) * SIDE] = frame[:SIDE, :SIDE]

    indexed(out, colours).save(OUT, optimize=True)


if __name__ == '__main__':
    main()
