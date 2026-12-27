"""The last red leaves of the Laterite Road's white tree in the wind, each on its own stalk, for `pk_road_grown.py`."""
import numpy as np

from pk_shared_lib import onto_ramp
from pk_sheet import clear, regions, solid

# where a leaf goes about its stalk
TURNS = ((0, 0), (-1, 0), (-1, 1), (0, 1))
LEAF = ('6e2a1e', '96391f', 'bc5426', 'd97a35')
CRUMB, LEAST = 7, 3
# the lowest row a leaf still hangs on
CROWN_FOOT = 94


def is_leaf(art):
    """What is red, and the crumbs of a leaf that hang on no twig."""
    red, green, blue = (art[..., i] for i in range(3))
    crown = np.arange(len(art))[:, None] < CROWN_FOOT - 2
    leaf = solid(art) & crown & (red > green * 1.7) & (red > 90) & (red > blue * 1.7)
    rest = solid(art) & crown & ~leaf
    for left, top, right, bottom, size in regions(rest, 1):
        if size < CRUMB:
            leaf[top:bottom, left:right] |= rest[top:bottom, left:right]

    return leaf


def whole_ones(leaves):
    """The leaves without their crumbs: of a pixel or two nobody makes a leaf."""
    out = leaves.copy()
    for left, top, right, bottom, size in regions(leaves, 1):
        if size < LEAST:
            out[top:bottom, left:right] = False

    return out


def stalked(bare, leaves):
    """From the middle of every leaf a stalk to the twig next to it, in that twig's own ink: the leaf goes about its end."""
    out = bare.copy()
    twigs = np.argwhere(solid(bare))
    for left, top, right, bottom, _ in regions(leaves, 1):
        there = np.argwhere(leaves[top:bottom, left:right]) + (top, left)
        middle = there[np.argmin(np.abs(there - there.mean(0)).sum(1))]
        twig = twigs[np.argmin(np.hypot(*(twigs - middle).T))]
        out = tied(out, twig, middle)

    return out


def trunk_of(bare):
    """What hangs together with the trunk, whose foot is the picture's lowest row."""
    whole = solid(bare)
    found = np.zeros_like(whole)
    found[-1] = whole[-1]
    while True:
        near = found.copy()
        near[1:] |= found[:-1]
        near[:-1] |= found[1:]
        near[:, 1:] |= near[:, :-1].copy()
        near[:, :-1] |= near[:, 1:].copy()
        near &= whole
        if (near == found).all():
            return found

        found = near


def joined(bare):
    """The painter's thinnest twigs broke off when his tree was made small: each goes back to the tree by its nearest end, and dots go."""
    out = bare.copy()
    tree_pixels = np.argwhere(trunk_of(bare))
    for left, top, right, bottom, size in regions(solid(bare) & ~trunk_of(bare), 1):
        if size < LEAST:
            out[top:bottom, left:right] = 0
            continue
        twig = np.argwhere(solid(bare[top:bottom, left:right])) + (top, left)
        far = np.hypot(*(twig[:, None] - tree_pixels[None]).transpose(2, 0, 1))
        end, start = np.unravel_index(np.argmin(far), far.shape)
        out = tied(out, tree_pixels[start], twig[end])

    return out


def tied(art, start, end):
    """A line of one pixel from one to the other, in the first one's ink."""
    far = max(1, int(np.abs(end - start).max()))
    for i in range(far + 1):
        y, x = np.round(start + (end - start) * i / far).astype(int)
        if not solid(art[y:y + 1, x:x + 1])[0, 0]:
            art[y, x] = art[tuple(start)]

    return art


def leafless(art):
    """The tree without its leaves, and the leaves by themselves, a picture for each beat."""
    red_ones = is_leaf(art)
    leaves = whole_ones(red_ones)
    bare = art.copy()
    bare[red_ones] = 0
    bare = stalked(joined(bare), leaves)
    red = onto_ramp(art, LEAF, lambda one: leaves)
    frames = {f'road/red-leaves-{beat}': leaves_at(beat, red, leaves) for beat in range(len(TURNS))}

    return {'road/bare-tree': bare, **frames}


def leaves_at(beat, whole, leaves):
    out = clear(len(whole), whole.shape[1])
    for i, (left, top, right, bottom, _) in enumerate(regions(leaves, 1)):
        # neighbours are never on one beat
        dx, dy = TURNS[(beat + i * 3 + top) % len(TURNS)]
        for y, x in zip(*np.nonzero(leaves[top:bottom, left:right])):
            out[top + y + dy, max(0, left + x + dx)] = whole[top + y, left + x]

    return out[:CROWN_FOOT]
