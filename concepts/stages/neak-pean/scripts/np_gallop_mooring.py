"""The tree on the old landing where the road leaves the dyke's lake: the Edge's scene ends and the Gallop's
begins behind its trunk (`cutAt` in neak-pean-scene-edge.js), which goes on out of the top of the screen. It
is the tall one of `chatgpt/rework/o-trees-b.png`, whole and on the painter's own pixels, in the tones of the
tree at the ride's other end; both zones lay it, each on its own side of the border."""
import numpy as np
from PIL import Image

from np_art import BACKDROPS, trimmed
from np_gallop_covers import neighbourly
from np_gallop_own import REWORK, figures_of, own_pixels, without_pink
from np_planes import calmed
from np_settle import settled

PITCH, NEAR = 6, 0.02
# how much of the way its colours go to the gate's tree
MUCH = 0.86


def trunk_of(picture):
    """The middle column of its trunk, half way up."""
    row = np.flatnonzero(np.asarray(picture)[int(picture.height * 0.7), :, 3])

    return int(row.min() + row.max()) // 2


def centred(tree):
    """A piece is placed by its middle: here that is the trunk."""
    middle = trunk_of(tree)
    half = max(middle, tree.width - middle)
    out = Image.new('RGBA', (2 * half, tree.height))
    out.alpha_composite(tree, (half - middle, 0))

    return out


def main():
    painted = figures_of(without_pink(own_pixels(REWORK / 'o-trees-b.png', PITCH, exact=True)))[-1]
    tree = centred(calmed(settled(neighbourly(trimmed(painted), MUCH), NEAR)))
    tree.save(BACKDROPS / 'dress/gl-first-tree.png', optimize=True)
    print(tree.size, len(tree.getcolors(1 << 20)), 'colours')


if __name__ == '__main__':
    main()
