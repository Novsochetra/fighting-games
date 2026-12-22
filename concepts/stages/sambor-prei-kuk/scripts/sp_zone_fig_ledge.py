"""The lump of the fig tower's plinth that a root still holds up (the ledge at col 25 to 29, 64 wide):

    fi-ledge-prop    what carries it, behind the fight: two roots up out of the ground that spread under the
                     stone, their heads inside it
    fi-ledge-grip    the two that came over its lips and bend down to the ground, no wider than the stone, all of
                     its lit brick bare between them (three rows stand on the ledge)
    fi-nest-fork     a bird's nest in the fork of a root's stub, the bowl `fi-nest`'s own

    python3 sp_zone_fig_ledge.py [--look]
"""
import numpy as np
from PIL import Image

import sp_art as art
from sp_dress_kit import dice, save
from sp_zone_fig_draw import BARK, blank, looked, only_looking, root

# in the shade under the stone, and the far roots behind the near ones
SHADED = [(158, 156, 130), (128, 128, 104), (98, 106, 88), (68, 82, 78), (44, 56, 60)]
DEEP = [(112, 114, 94), (88, 94, 80), (68, 80, 74), (50, 64, 66), (36, 48, 54)]
RIM = (30, 40, 46)
WIDE = 64


def rimmed(values, side=(1, 1)):
    """a dark edge on the far side of each root, so it stands off the brick and the roots behind it"""
    solid = values[..., 3] > 0
    below = np.zeros_like(solid)
    below[:, side[0]:] |= solid[:, :-side[0]]
    below[side[1]:] |= solid[:-side[1]]
    values[below & ~solid] = (*RIM, 255)

    return values


def bent(points, steps=6):
    """a root is never a row of straight lengths: the same points on one soft curve"""
    rows = np.array([points[0], *points, points[-1]], float)
    out = []
    for before, start, end, after in zip(rows, rows[1:], rows[2:], rows[3:]):
        for step in range(steps):
            t = step / steps
            slope, turn = end - before, 2 * before - 5 * start + 4 * end - after
            out.append(tuple(0.5 * (2 * start + slope * t + turn * t * t + (3 * start - before - 3 * end + after) * t ** 3)))

    return [(x, y, max(0.5, wide)) for x, y, wide in [*out, tuple(rows[-1])]]


def layered(size, name, layers):
    """each layer of roots over the one before, on an edge of its own"""
    rng = dice(name)
    out = Image.fromarray(blank(*size), 'RGBA')
    for tones, roots in layers:
        values = blank(*size)
        for points in roots:
            root(values, bent(points), rng, tones)

        out.alpha_composite(Image.fromarray(rimmed(values), 'RGBA'))

    return out


def prop():
    far = [
        [(18, 42, 3.4), (16, 32, 2.4), (18, 20, 2), (13, 9, 1.8), (6, 2, 1.8)],
        [(50, 42, 3), (48, 32, 2.2), (44, 22, 1.8), (49, 10, 1.6), (57, 2, 1.8)],
    ]
    near = [
        [(33, 42, 6), (31, 35, 4.4), (33, 27, 3.8), (31, 17, 3.4), (22, 8, 3), (13, 2, 3)],
        [(33, 28, 3), (38, 19, 3), (45, 10, 2.6), (48, 1, 2.8)],
        [(30, 37, 2.8), (22, 40, 1.8), (13, 42, 1)],
        [(35, 37, 2.8), (43, 40, 1.8), (53, 42, 1)],
    ]

    return layered((WIDE, 42), 'fi-ledge-prop', [(DEEP, far), (SHADED, near)])


def grip():
    # row 3 is the ledge's walk line, row 43 the ground's
    front = [
        [(11, 4, 1), (8, 3, 1.8), (4, 5, 2.4), (4, 15, 2.6), (8, 24, 2.2), (6, 33, 1.9), (3, 40, 1.8), (0, 43, 1)],
        [(7, 30, 1.5), (11, 38, 1.3), (18, 43, 0.8)],
        [(53, 4, 1), (56, 3, 1.8), (60, 5, 2.4), (60, 15, 2.6), (56, 25, 2.2), (57, 33, 1.9), (61, 40, 1.7), (64, 43, 1)],
        [(57, 31, 1.5), (52, 39, 1.2), (45, 43, 0.8)],
    ]

    return layered((WIDE, 44), 'fi-ledge-grip', [(BARK, front)])


def bowl():
    """the nest alone, off the twig it was painted on, its navy side calmed to the wood's own shade"""
    values = np.asarray(Image.open(art.GAME / 'backdrops/sambor-prei-kuk/dress/fi-nest.png').convert('RGBA')).copy()
    values[13:] = 0
    red, blue = values[..., 0].astype(int), values[..., 2].astype(int)
    navy = (values[..., 3] > 0) & (blue > red + 4)
    values[navy, :3] = (52, 58, 54)
    black = (values[..., 3] == 255) & (values[..., :3].max(axis=2) < 40)
    values[black, :3] = (46, 42, 38)

    return Image.fromarray(values, 'RGBA')


def nest():
    size = (37, 33)
    stub = [
        [(15, 33, 4.2), (17, 26, 3.4), (18, 20, 3)],
        [(17, 22, 2.6), (11, 16, 2.1), (6, 11, 1.7), (4, 6, 1)],
        [(18, 21, 2.6), (25, 15, 2.1), (30, 10, 1.7), (33, 4, 1)],
        [(15, 31, 2), (8, 32, 1.2)], [(18, 31, 2), (26, 32, 1.1)],
    ]
    out = layered(size, 'fi-nest-fork', [(BARK, stub)])
    out.alpha_composite(bowl(), (1, 3))

    return out


def main():
    made = {'fi-ledge-prop': prop(), 'fi-ledge-grip': grip(), 'fi-nest-fork': nest()}
    looked(made, 10)
    if not only_looking():
        for name, image in made.items():
            save(image, name)

    print({name: image.size for name, image in made.items()})


if __name__ == '__main__':
    main()
