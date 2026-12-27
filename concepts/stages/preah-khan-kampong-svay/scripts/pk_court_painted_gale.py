"""What the wings of Krut drive before them (`sprites/fx/krutDust…`), strip by strip: loose tongues of the painted storms, moved by whole
pixels, that go tone by tone, their shade first. Each strip has the frames and the size of the script's own dust that it stands for.

    ~/flux3-env/bin/python pk_court_painted_gale.py
"""
import numpy as np
from PIL import Image

from pk_court_painted_gale_parts import thinned, tongue
from pk_court_painted_storm_bank import without_hairs
from pk_sheet import OUT
from pk_wall_painted_cut import flip, lay_on, solid

FX = OUT.parents[1] / 'sprites/fx'
RIGHT, LEFT = True, False
# how much of a tongue has gone by the end of a strip, from the picture on in which it begins to go
GOES = (0, 0.3, 0.55, 0.75, 0.88, 0.95)

# the round foot of a heap goes so far down into the floor, or the sky shows under it
SUNK = 6
# how deep a sheet lies in the floor, picture by picture: it comes up out of it and goes down into it whole
LOW = (8, 4, 1, 0, 0, 2, 5, 8, 10)


def gone(turn, first, slow=1):
    return GOES[min(max(turn - first, 0) // slow, len(GOES) - 1)]


def ring(turn):
    """Where he lands two heaps run apart, no twins."""
    if turn < 2:
        return [('small', LEFT, 66 - 10 * turn, 58, 0.5 - 0.5 * turn), ('dart', RIGHT, 134 + 10 * turn, 58, 0.5 - 0.5 * turn)]
    out = min(3 * (turn - 2), 20)

    return [('foot', LEFT, 26 - out, 58, gone(turn, 5, 2)), ('big', RIGHT, 128 + out, 58 + SUNK, gone(turn, 4, 2))]


def crest(turn, way):
    place = (0, 1, 2, 2, 1, 0)[turn]

    return [(('small', 'dart')[turn // 3], way, -2 + place if way else 2 - place, 20, 0)]


def wake(turn, way, name):
    return [(name, way, 13 + (turn if way else -turn), 24, 0.6 - 0.3 * turn if turn < 2 else gone(turn, 3))]


def gust(turn, way):
    """Low tongues that run one after the other. With its shade gone first the sky beside a wall would shine through one, so it sinks."""
    out = [('chip', 2 + 6 * turn, 2), ('fold', 23 + 7 * turn, 0)]

    return [(name, way, at if way else 124 - at - tongue(name).shape[1], 14 - over + LOW[turn], 0) for name, at, over in out]


def grit(turn):
    out, share = 4 * turn, gone(turn, 3, 2)

    return [('small', LEFT, max(24 - out, 0), 24 + turn, share), ('dart', RIGHT, min(58 + out, 80), 26 + turn, share)]


def bow(turn):
    share = (0.5, 0, 0, 0.3, 0.7, 0.9)[turn]

    return [('small', RIGHT, 2 + 18 * turn, 16, share), ('dart', RIGHT, 14 + 17 * turn, 40, share), ('nose', RIGHT, 4 + 18 * turn, 70, share)]


def thin_bow(turn):
    share = (0.6, 0.2, 0, 0.4, 0.7, 0.9)[turn]

    return [('dart', RIGHT, 4 + 9 * turn, 24, share), ('small', RIGHT, 1 + 10 * turn, 50, share)]


def stroke(turn):
    share = (0.5, 0, 0, 0.4, 0.7, 0.9)[turn]

    return [('dart', RIGHT, 2 + 12 * turn, 22, share), ('big', RIGHT, 6 * turn, 66, share)]


def gouge(turn):
    return [('foot', LEFT, -1, 8, GOES[turn])]


# each strip: what is in a frame of it, its frames and their size
STRIPS = {
    'krutDustRing': (ring, 13, (244, 58)),
    **{f'krutDustCrest{end}': (lambda turn, way=way: crest(turn, way), 6, (48, 20)) for end, way in (('', RIGHT), ('Left', LEFT))},
    **{f'krutDustWake{look}{end}': (lambda turn, way=way, name=name: wake(turn, way, name), 9, (72, 24))
       for end, way in (('', RIGHT), ('Left', LEFT)) for look, name in (('', 'small'), ('B', 'dart'))},
    **{f'krutDustGust{end}': (lambda turn, way=way: gust(turn, way), 9, (124, 14)) for end, way in (('', RIGHT), ('Left', LEFT))},
    'krutDustGrit': (grit, 11, (128, 64)),
    'krutDustBow': (bow, 6, (152, 72)),
    'krutDustBowThin': (thin_bow, 6, (100, 56)),
    'krutDustStroke': (stroke, 6, (112, 68)),
    'krutDustGouge': (gouge, 6, (91, 8)),
}


def frame(parts, size):
    """`parts`: a tongue, whether it points to the right, its column, the row past its foot, and how much of it has gone."""
    on = np.zeros((size[1], size[0], 4))
    for name, right, column, foot, share in parts:
        piece = thinned(tongue(name), share)
        lay_on(on, flip(piece) if right else piece, column, foot - piece.shape[0])

    return without_hairs(on)


if __name__ == '__main__':
    for name, (parts, count, size) in STRIPS.items():
        art = np.concatenate([frame(parts(turn), size) for turn in range(count)], 1).round().astype(np.uint8)
        art[~solid(art)] = 0
        Image.fromarray(art).save(FX / f'{name}.png', optimize=True)
        print(name, count, size)
