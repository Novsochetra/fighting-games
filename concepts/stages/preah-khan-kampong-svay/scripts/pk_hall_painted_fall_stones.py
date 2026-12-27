"""The stones the hall of the fall is laid of, found one by one in the paintings: here those of `gal-fall`, the last screen of the
way down, in `pk_hall_painted_fall_plain.py` those of the plain wall.

A picture is here three numbers for each pixel: its painted lightness, the kind of its stone, and the stone's own number, which
is negative in the joint round it."""
from functools import cache

import numpy as np

from pk_wall_painted_cut import painting
from pk_wall_painted_stones import closed_in, grown, parts, spread

FALL = 'gal-fall'
LIGHT, KIND, STONE = range(3)
KINDS = ('rust', 'umber', 'brown', 'wine', 'sand', 'grey')
# where the near masonry of `gal-fall` begins, from each of these rows on, and that its lit edge is this light
NEAR = ((0, 400), (6, 361), (7, 331), (23, 310), (43, 304), (58, 283), (61, 269), (101, 244), (104, 235), (111, 230), (126, 223),
        (136, 188), (144, 186), (161, 181), (170, 155), (189, 149), (194, 128), (199, 123), (204, 118))
EDGE = 46
# in it a stone stands out from the darkest pixel round it by so much of the way to the lightest
OUT, FLAT, DARK, SMALL = 0.45, 3.2, 13, 25
# what belongs to a stone of the near masonry though its edge or the picture's own cuts it off: a box, first and past the last
TOO = ((266, 183, 291, 206), (311, 25, 351, 57), (130, 199, 170, 216), (237, 199, 265, 216))


def lightness(art):
    """CIE L, 0 to 100."""
    share = np.asarray(art, float) / 255
    linear = np.where(share > 0.04045, ((share + 0.055) / 1.055) ** 2.4, share / 12.92)
    seen = linear @ np.array([0.2126, 0.7152, 0.0722])

    return np.where(seen > 0.008856, 116 * np.cbrt(seen) - 16, 903.3 * seen)


def window(how, values, reach):
    padded = np.pad(values, reach, mode='edge')

    return how(np.lib.stride_tricks.sliding_window_view(padded, (2 * reach + 1,) * 2), axis=(-1, -2))


def kind_of(colour):
    """By its middle colour: how much green and how much blue it has to its red."""
    green, blue = colour[1] / colour[0], colour[2] / colour[0]
    if green > 0.5:
        return KINDS.index('sand' if colour[0] > 130 else 'brown')

    return KINDS.index('wine' if green < 0.42 and blue > 0.26 else 'rust')


def picture_of(art, names, reach):
    """`names`: the stones' numbers. What lies round a stone is its own joint."""
    owned = spread(names, reach)
    out = np.dstack([lightness(art), np.zeros(names.shape), np.where(names > 0, names, -owned)])
    for name in np.unique(names[names > 0]):
        light = lightness(art[names == name])
        # the lit half of a stone says nothing of its kind
        shade = art[names == name][light <= np.median(light)]
        out[owned == name, KIND] = kind_of(np.median(shade, 0))

    return out


@cache
def near_edge():
    """The first column of the near masonry in each row of `gal-fall`: where its lit edge begins."""
    light = lightness(painting(FALL))
    first = np.array([[column for start, column in NEAR if start <= row][-1] for row in range(len(light))])
    edge = np.full(len(light), light.shape[1])
    for row, column in enumerate(first):
        lit = np.flatnonzero(light[row, column:column + 60] > EDGE)
        # where the edge is broken off it goes on from the row over it
        edge[row] = column + lit[0] if len(lit) else edge[max(row - 1, 0)]

    return edge


@cache
def scene(near):
    """The far wall of `gal-fall`, or its near masonry with its lit edge."""
    art = painting(FALL)
    light, columns = lightness(art), np.arange(art.shape[1])
    here = (columns >= near_edge()[:, None]) == near
    rim = grown(columns >= near_edge()[:, None], 2) & (light > EDGE) if near else np.zeros(light.shape, bool)
    seen = np.where(here & ~rim, light, DARK - 1)
    soft = window(np.mean, seen, 1) / 2 + seen / 2
    most, least = window(np.max, soft, 3), window(np.min, soft, 4)
    stone = ((soft - least > OUT * np.maximum(most - least, 1e-3)) | (most - least < FLAT)) & (soft > DARK)
    found = parts(window(np.max, window(np.min, stone, 1), 1))
    names, count = np.zeros(light.shape, int), 0
    for name in np.unique(found[found > 0]):
        # a gap in its outline no wider than four pixels is painted light, and no way in
        body = np.pad(found == name, 4)
        shut = closed_in(body | ~grown(~grown(body, 2), 2))[4:-4, 4:-4] & here
        if shut.sum() > SMALL:
            count += 1
            names[shut] = count
    for x0, y0, x1, y1 in TOO if near else ():
        box = names[y0:y1, x0:x1]
        box[((light > DARK + 2) & here & ~rim)[y0:y1, x0:x1]] = np.bincount(box[box > 0]).argmax()

    out = picture_of(art, names, 24)
    if not near:
        # what the near masonry hides, and the glow at its edge, belongs to no stone of the wall behind it
        out[grown(~here, 2), STONE] = 0

    return out
