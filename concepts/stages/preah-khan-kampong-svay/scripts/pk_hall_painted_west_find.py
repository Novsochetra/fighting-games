"""Finds the stones of ChatGPT's paintings of the landing, and lifts one out whole by any pixel of it, as lightness alone: its
painted marks, its worn corners and its light edge, without the light or the shade the painting laid over it."""
from functools import cache

import numpy as np

from pk_hall_painted_fall_stones import lightness, window
from pk_wall_painted_cut import flip, painting
from pk_wall_painted_fitted import fitted
from pk_wall_painted_stones import grown

# two stones that touch in a painting: the box of what is joint between them
CUTS = {
    'gal-landing-parts': ((211, 37, 222, 39), (21, 17, 52, 18), (43, 10, 44, 17), (76, 14, 77, 28), (93, 10, 94, 28),
                          (113, 17, 114, 29), (130, 17, 131, 28), (161, 17, 162, 26), (134, 40, 135, 57), (87, 40, 88, 57),
                          (42, 70, 43, 90), (61, 71, 62, 82), (8, 57, 197, 58),
                          (76, 25, 94, 27), (124, 26, 131, 28), (28, 122, 64, 123), (18, 135, 32, 136), (10, 146, 29, 147), (62, 135, 84, 136), (70, 147, 84, 148)),
    'gal-landing-2': ((133, 12, 142, 16), (0, 46, 24, 47)),
}
# a pixel is stone if it stands out from the darkest one round it by so much of the way to the lightest, and is no darker than this
OUT, FLAT, DARK, SMALL = 0.36, 3.2, 9.5, 14
KEY = 26
# the light the painting laid on a stone is the middle one of so many pixels to every side
REACH = 4
# painted with a fine checker on its faces and stitches along its rims: there a pixel is what most of those beside it are, and
# what is left of its marks is so many times as strong, as they are on the other paintings
CHECKERED, BESIDE, STRONGER = ('gal-landing-2',), 1, 2.4


def together(mask):
    """A number for everything that hangs together, row by row."""
    out, parent, before = np.zeros(mask.shape, int), [0], []

    def root(number):
        while parent[number] != number:
            number = parent[number]

        return number

    for row, line in enumerate(np.pad(mask, ((0, 0), (1, 1)))):
        ends, now = np.flatnonzero(line[1:] != line[:-1]), []
        for first, past in zip(ends[::2], ends[1::2]):
            over = sorted({root(name) for start, end, name in before if start < past and end > first})
            if not over:
                parent.append(len(parent))
                over = [len(parent) - 1]
            for name in over[1:]:
                parent[name] = over[0]
            now.append((first, past, over[0]))
            out[row, first:past] = over[0]
        before = now

    return np.array([root(number) for number in range(len(parent))])[out]


def closed_in(mask):
    """A mask with its holes."""
    outside = together(np.pad(~mask, 1, constant_values=True))

    return (outside != outside[0, 0])[1:-1, 1:-1]


@cache
def found(source):
    """The number of the stone each pixel is of, 0 in the joints, and the painted lightness."""
    art = painting(source)
    light, key = lightness(art), np.minimum(art[..., 0], art[..., 2]) - art[..., 1] > KEY
    seen = np.where(key, 0, light)
    soft = window(np.mean, seen, 1) / 2 + seen / 2
    most, least = window(np.max, soft, 3), window(np.min, soft, 4)
    stone = ((soft - least > OUT * np.maximum(most - least, 1e-3)) | (most - least < FLAT)) & (soft > DARK) & ~key
    for left, top, right, foot in CUTS.get(source, ()):
        stone[top:foot, left:right] = False

    names, count = np.zeros(light.shape, int), 0
    thick = together(window(np.max, window(np.min, stone, 1), 1) & stone)
    for name in np.unique(thick[thick > 0]):
        body = np.pad(thick == name, 4)
        shut = closed_in(body | ~grown(~grown(body, 2), 2))[4:-4, 4:-4] & ~key & (names == 0)
        if shut.sum() > SMALL:
            count += 1
            names[shut] = count

    return names, light


def middle_round(light, own, reach):
    """The middle light of a stone's own pixels round each of them."""
    spots = np.pad(np.where(own, light, np.nan), reach, constant_values=np.nan)
    round_it = np.lib.stride_tricks.sliding_window_view(spots, (2 * reach + 1,) * 2)[own]

    out = np.zeros(light.shape)
    out[own] = np.nanmedian(round_it.reshape(len(round_it), -1), 1)

    return out


def evened(light, own):
    """A stone without the light that fell on it: 1 is its own middle, more is a light edge, less a pit."""
    return light / np.where(own, middle_round(light, own, REACH), 1) * own


@cache
def lifted(source, at, wider=0, higher=0, turned=False):
    """`at`: a column and row in it. Three times its lightness, 100 in its middle, and where it is: as the other scripts lay it. So
    many columns wider and rows higher, or fewer."""
    names, light = found(source)
    own = names == names[at[1], at[0]]
    if not names[at[1], at[0]]:
        raise SystemExit(f'{source}: no stone at {at}')
    rows, columns = np.flatnonzero(own.any(1)), np.flatnonzero(own.any(0))
    box = np.s_[rows[0]:rows[-1] + 1, columns[0]:columns[-1] + 1]
    even = evened(light[box], own[box]) * 100
    if source in CHECKERED:
        even = 100 * (middle_round(even, own[box], BESIDE) / 100) ** STRONGER

    piece = np.dstack([even, even, even, own[box] * 255.0])
    piece = fitted(piece, wider, higher) if wider or higher else piece

    return flip(piece) if turned else piece


def corner(source, at):
    """The column and row where a stone's box begins in its painting."""
    names, _light = found(source)
    rows, columns = np.nonzero(names == names[at[1], at[0]])

    return columns.min(), rows.min()
