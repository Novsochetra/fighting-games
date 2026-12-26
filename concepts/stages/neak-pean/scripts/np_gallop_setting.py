"""How a painted thing is set in the Gallop's lake: its air, its image in the water, and the lake broken
about its foot. The layers themselves are composed in np_layers_water_gallop.py."""
import numpy as np
from PIL import Image

import np_gallop_plants as growing
import np_gallop_wood as wood
from np_art import graded
from np_gallop_brush import tone
from np_gallop_own import aired as hazed
from np_layers_water_kit import mirrored, rgb
from np_layers_water_mirror import Water

AIR = '#b3bda9'
FOAM = '#c9d0b4'
TONES = 56
# what stands in the lake is seen against the light of a hazy morning: nothing in it is white
MORNING = (0.77, 0.76, 0.70)


def morning(piece, saturation):
    return graded(piece, MORNING, saturation)


def wet_feet(picture, feet, seed):
    """The lake broken round each trunk: a short stroke on the side the light comes from, a shorter
    one lower on the other, never a level line through it. `feet` are (left, right, row)."""
    chance = np.random.default_rng(seed)
    out = np.asarray(picture).copy()
    for left, right, row in feet:
        wet = (rgb(FOAM) * 0.6 + tone(row) * 0.4).astype(int)
        far = int(chance.integers(2, 5))
        for start, stop, down in (
            (left - far, left + 1, 0),
            (right, right + int(chance.integers(1, 4)), int(chance.integers(0, 2))),
            (left + int(chance.integers(0, 3)), right + 1, 1),
        ):
            out[row + down, max(0, start):max(0, stop)] = (*wet, 255)

    return Image.fromarray(out)


class Lake(Water):
    """A layer of the Gallop: what is added to it gets its air first, and trees their own wet feet."""

    def __init__(self, width, seed):
        super().__init__(width, tone, FOAM, seed)
        self.feet = []

    def stand(self, piece, x, row, air, share=0.36, **place):
        return self.add(hazed(piece, air, rgb(AIR)), x, row, share, **place)

    def tree(self, piece, x, row, air, flip=False):
        """A drowned tree: `x` is the middle of its foot."""
        turned = mirrored(piece) if flip else piece
        foot = np.flatnonzero(np.asarray(turned)[-1, :, 3])
        left = x - int(foot.mean())
        self.feet.append((left + int(foot[0]), left + int(foot[-1]) + 1, row))

        return self.stand(morning(turned, 0.8), left, row, air, foam=False)

    def painted(self, colours=TONES):
        return wet_feet(super().painted(colours), self.feet, self.seed)


def grove(lake, trees, air):
    """(which tree, its foot's column, its row, turned) for each of a loose group."""
    stock = wood.trees(2)
    for which, x, row, flip in trees:
        lake.tree(stock[which], x, row, air, flip)


# the trees of a grove by name, in the order `grove` has them
GREAT, STORK, BARE, LEANING, FORK, SLIGHT = range(6)


def lilies(lake, plants):
    """Clumps on the water at half their size, each (which of np_gallop_plants, its left column, its row,
    turned): one alone each time, never the one that stands before it in the field nearer by (gallop-fields.js)."""
    for which, x, row, flip in plants:
        leaf = growing.lit(which, 2 * growing.OWN)
        lake.stand(mirrored(leaf) if flip else leaf, x, row, 0.34, 0.6, foam=False, deep=4)


def shore_foam(picture, x0, x1, row, seed):
    """Where far land meets the water: strokes of light of uneven length, fainter toward its ends."""
    chance = np.random.default_rng(seed)
    out = np.asarray(picture).copy()
    x = x0
    while x < x1:
        run = int(chance.choice([1, 2, 3, 5, 9]))
        edge = min(1.0, min(x - x0, x1 - x) / 24 + 0.25)
        inside = slice(max(x, 0), min(x + run, x1, picture.width))
        under = out[row, inside, :3].astype(float)
        out[row, inside, :3] = (under + (rgb(FOAM) - under) * 0.55 * edge).round()
        out[row, inside, 3] = np.maximum(out[row, inside, 3], int(190 * edge))
        x += run + int(chance.choice([3, 5, 8, 14]))

    return Image.fromarray(out)
