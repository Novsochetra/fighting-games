"""The trees at the road's own depth: the silk-cotton giant and the root that walks out of it, and the
strangler fig astride the dividing wall, from `o-giant` and `o-fig`.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from np_art import graded, labelled, trimmed
from np_layers_temple_kit import image, pixels
from np_pools_paint import art, settled, things

PAINTINGS = Path.home() / 'ComfyUI-Shared/output'
# the giant's thickest front root, along its upper side from the trunk down to the walk's third leg and down
# that leg: what the walk has beyond this line lies behind the giant. In the zone's offsets and rows
FRONT_ROOT = [(2, 60), (0, 67), (-3, 72), (-5, 76), (-7, 81), (-10, 84), (-14, 87), (-19, 90), (-23, 93), (-28, 96), (-32, 100), (-34, 104),
              (-37, 108), (-40, 113), (-42, 118), (-43, 126), (-43, 135), (-39, 142), (-34, 148), (-29, 156), (-29, 170), (40, 170), (40, 60)]
# how far the bark is quieted
QUIET = 0.18
# the offset and the row its picture begins at
WALK = (-141, 84)


def bark(piece):
    """Pale old bark without its rose shades, the bricks in it as brown as the walls'."""
    values = pixels(graded(piece, multiply=(0.97, 1.02, 0.9), saturation=0.86))
    bricks = pixels(graded(piece, multiply=(1.08, 1.18, 1.06), saturation=0.72))
    red = is_brick(pixels(piece))
    values[red] = bricks[red]

    return image(values)


def is_brick(values):
    red, green, blue = (values[..., i].astype(int) for i in range(3))

    return (red - green > (green - blue) * 2.2) & (red - green > red * 0.3) & (values[..., 3] > 0)


def giant():
    return settled(bark(things('o-giant', None, 40)[0]), QUIET, 24)


def root_walk():
    """The great side root, a fifth of the painting: as long between its ends as the way over it, and grown out
    from behind the giant's front root, which stands in the layer under it."""
    walk = settled(bark(things('o-giant', 307, 40)[1]), QUIET, 24)
    mask = Image.new('L', walk.size, 255)
    ImageDraw.Draw(mask).polygon([(x - WALK[0], y - WALK[1]) for x, y in FRONT_ROOT], fill=0)

    return Image.composite(walk, Image.new('RGBA', walk.size), mask)


def fig():
    """The fig without the painting's own wall, so its roots hold the stones the road is built of."""
    whole = trimmed(art('o-fig', 128, 40))
    values = pixels(whole)
    light = values[..., :3].astype(int).sum(axis=2)
    wood = (values[..., 3] > 0) & ~is_brick(values) & (light > 230)
    kept = widest(wood)
    rim = kept.copy()
    for axis in (0, 1):
        for step in (-1, 1):
            rim |= np.roll(kept, step, axis=axis)

    rows = np.arange(values.shape[0])[:, None]
    values[~rim & (rows > WALL_TOP)] = 0

    return bark(image(closed(values)[:-2]))


# the fig's picture is all tree down to this row, and roots on a wall under it
WALL_TOP = 88
# the two hollows that go on under that row, to where the roots cross: a place in each, its column and its row
HOLLOWS, DEEP = ((41, 90), (65, 90)), (33, 26, 29)


def closed(values):
    """No hollow of the tree ends on the level row its wall was taken away from: it is as dark all the way down."""
    labels, _ = labelled(values[..., 3] == 0)
    for column, row in HOLLOWS:
        values[labels == labels[row, column]] = (*DEEP, 255)

    return values


def widest(mask, least=60):
    """What hangs together with at least `least` pixels: roots, not the lichen on a brick."""
    labels, count = labelled(mask)
    sizes = np.bincount(labels.ravel(), minlength=count + 1)
    keep = sizes >= least
    keep[0] = False

    return keep[labels]
