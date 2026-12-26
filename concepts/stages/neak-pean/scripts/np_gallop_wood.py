"""What the Gallop's running layers are composed of, each cut from its painting on the painter's own
pixels, or on exactly two of them where it stands farther off: the drowned silver trees, tree islands,
ruins and the front's dark plants."""
from functools import lru_cache

import numpy as np
from PIL import Image

from np_art import graded, pieces, raw_path
from np_gallop_own import REWORK, own_pixels, without_pink

PAINTED = REWORK.parent
TREES, NEAR = PAINTED / 'dead-trees.png', REWORK / 'g-front.png'
# their shaded side leans to lilac, which this lake has none of
SILVER = (1.0, 1.0, 0.88)
# picture px to one of the painter's own pixels
OWN = {TREES: 8.04, NEAR: 4}


@lru_cache(maxsize=None)
def cut(path, size, gap=2, rows=False):
    return pieces(without_pink(own_pixels(path, size, exact=True)), gap=gap, smallest=60, rows=rows)


def footless(piece, rows):
    """Without the grass a tree was painted in: the lake stands there."""
    return piece.crop((0, 0, piece.width, piece.height - rows))


@lru_cache(maxsize=None)
def trees(halves):
    """The dead trees, `halves` 1 for near by and 2 for farther off: the great one, the stork's, the
    egrets' (none so far off), the leaning one, the fork, the slight one, and near by the stump."""
    grown = cut(TREES, OWN[TREES] * halves, gap=4 // halves)

    return [graded(footless(tree, 11 // halves), SILVER) for tree in grown]


def without_violet(piece):
    pixels = np.asarray(piece).copy()
    red, green, blue = (pixels[..., channel].astype(int) for channel in range(3))
    pixels[(blue > red + 12) & (blue > green + 12) & (blue > 110)] = 0

    return Image.fromarray(pixels)


@lru_cache(maxsize=None)
def ruins(halves=1):
    """The causeway's painting above the violet water it was painted in: the nest tree, the gate, the
    sluice, the tree island and the pillars."""
    whole = cut(raw_path('cause-mid'), 5.45 * halves, gap=0)

    return [footless(without_violet(piece), 4 - halves) for piece in whole]


def dry(piece):
    """Cut out of a whole scene, a bar of that scene's blue water came along beyond both ends of the
    land, and a few crumbs of its sky."""
    pixels = np.asarray(piece).copy()
    red, blue = pixels[..., 0].astype(int), pixels[..., 2].astype(int)
    pixels[blue > red + 45] = 0

    return max(pieces(Image.fromarray(pixels), gap=2, smallest=60), key=lambda land: land.width)


@lru_cache(maxsize=None)
def dark(piece, light=(0.62, 0.72, 0.68), saturation=0.85):
    """Before the raft, against the light."""
    return graded(piece, light, saturation)


@lru_cache(maxsize=None)
def near_things():
    """The cattails, the drowned branch and the mooring post, two px to a world px."""
    return pieces(own_pixels(NEAR, OWN[NEAR], colours=48, exact=True), gap=2, smallest=400)
