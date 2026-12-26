"""The two lotus pedestals on the Island's paving (`chatgpt/rework/i-paving-b`), into
`assets/backdrops/neak-pean/decks/`: a whole one in the great tree's roots and one with a broken corner at the
paving's end, and the whole one again as `npPoolSlab28`, for a slab whose scene names no picture. 28 wide and 16
high, the collision's own size, in the paving's own light. The tree's roots that lie over the first one are the
tree's own picture, pixel on pixel, `dress/is-tree-grip`: they stay when the stone is carried off; `dress/is-tree-bole` is its
trunk, for what lies behind that. And what the two
stand on once the freed water has laid them across the pool, `dress/is-footing-*`: courses of the bridge's own pier, each
cut at a joint, and each with its stone on it, `dress/is-laid-*` (src/render/scene/ambient/np-island/footings.js);
the wet foot of `is-laid-0` is in its hand repairs (np_touch.py).

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_zone_island_pedestals.py
"""
import numpy as np
from PIL import Image

from np_art import BACKDROPS, pieces, save
from np_settle import settled
from np_touch import lay_again
from np_zone_island_kit import picture_of, reworked, values_of
from np_zone_island_life import PAD, overlay
from np_zone_island_masonry import noon, walls
from np_zone_island_robbed import mass_from
from np_zone_island_tree import standing

# the painting's 1536 columns at the size that makes a pedestal 28 wide
ACROSS, SIZE = 150, (28, 16)
# the row the first one's top lies on, and the upper edge of the roots that lie over it there, column by column:
# its top shows on both sides of the root that comes down over it
TOP = 120
GRIP = ((0, 6, 9, 16, 20, 24, 28, 33), (124, 123, 118, 118, 122, 126, 129, 129))
# the tree's tones as np_zone_island.py settles them
TREE_NEAR, WIDE = 0.025, 384
# the rows of its trunk that the raft lies behind, and the last column of its long root there
BOLE = (92, 136, 120)
# it is paler behind the hero in the dusk of the overload: the rows it comes in over and goes out over, and toward what
DUSK_ROWS, DUSK_MIST, DUSK_SHARE, DUSK_TONE = (84, 102, 129, 136), (196, 212, 220), 0.17, (1.08, 1.16, 1.24)
# the middle pier's columns and first row, and the joints its two pieces end at
PIER, PIER_TOP, JOINTS = (84, 108), 45, (55, 65)
# the pool's own water is not drawn as far left as the first stone lies (`hidden` in 25-neak-pean-island.js), so that one
# is painted wet, in the pool's tone: from this row of it down to the lake's line, its first wet row the thinnest
WET, WET_TONE, WET_ROWS = 0.71, (20, 34, 32), (12, 24)


def pedestals():
    """Left to right, a whole one and a cracked one of each, as they stand under each other."""
    small = [one for one in pieces(reworked('i-paving-b', ACROSS, 32), gap=0, smallest=60, rows=True) if one.size == SIZE]

    return [noon(one) for one in small]


def footed(piece):
    """Its dark foot line in one length, the stone's own dark and never black: the crack ends over it, and
    lets no lake through."""
    values = values_of(piece)
    foot = values[-1]
    foot[(foot[:, 3] == 0) & (values[-2, :, 3] > 0)] = foot[foot[:, 3] > 0][0]
    stone = values[-1, :, 3] > 0
    values[-1, stone, :3] = values[-2, stone, :3] * 0.42

    return picture_of(values)


def grip():
    """The tree's own roots where they lie over the stone, on a screen of its own."""
    values = values_of(settled(standing(WIDE, 0), TREE_NEAR))
    rows, columns = np.mgrid[0:values.shape[0], 0:WIDE]
    over = (rows >= np.interp(columns, *GRIP)) & (rows < TOP + SIZE[1]) & (columns <= GRIP[0][-1])
    values[~over] = 0

    return picture_of(np.pad(values, ((0, 0), (PAD, 0), (0, 0))))


def tree_over_lake(top, foot):
    """The tree's trunk and its long root over the lake, these rows of the screen, out of the scenery as it is finished."""
    values = values_of(Image.open(BACKDROPS / 'island-temple.png')).copy()
    solid = values[..., 3] > 0
    tree = mass_from(solid, np.arange(solid.shape[1])[None] == 0)
    rows, columns = np.mgrid[0:solid.shape[0], 0:solid.shape[1]]
    values[~tree | (rows < top) | (rows >= foot) | (columns < PAD) | (columns >= PAD + BOLE[2])] = 0

    return values


def bole():
    """What the raft lies behind (src/render/ride/raft-sinks.js)."""
    return picture_of(tree_over_lake(*BOLE[:2]))


def bole_in_dusk():
    """The trunk paler and cooler, for the dusk of the overload, coming in and going out again by steps."""
    first, whole, last, foot = DUSK_ROWS
    values = tree_over_lake(first, foot)
    rows = np.arange(values.shape[0])
    share = np.clip(np.minimum((rows - first) / (whole - first), (foot - rows) / (foot - last)), 0, 1)
    values[..., :3] *= DUSK_TONE
    values[..., :3] += (np.array(DUSK_MIST) - values[..., :3]) * DUSK_SHARE
    values[..., 3] *= np.ceil(share * 5)[:, None] / 5

    return picture_of(values)


def wetted(piece, top):
    """As the pool wets it, `top` the row of the laid stone this piece begins on."""
    values = values_of(piece)
    rows = np.arange(values.shape[0]) + top
    depth = np.where((rows >= WET_ROWS[0]) & (rows < WET_ROWS[1]), 1.0, 0.0)
    depth[rows == WET_ROWS[0]] = 0.35
    stone = values[..., :3]
    values[..., :3] = stone + (stone * WET + WET_TONE - stone) * depth[:, None, None]

    return picture_of(values)


def footings():
    pier = walls()['pier']

    return [pier.crop((PIER[0], PIER_TOP, PIER[1], joint)) for joint in JOINTS]


def build():
    whole, broken, _, cracked = pedestals()
    ends = footed(whole), settled(footed(broken))
    for name, end in zip('AB', ends):
        save(end, f'decks/npIslePedestal{name}.png')

    save(footed(whole), 'decks/npPoolSlab28.png')
    overlay('is-tree-grip', [grip()])
    overlay('is-tree-bole', [bole()])
    overlay('is-tree-dusk', [bole_in_dusk()])
    # the one from the pool's far end has cracked in two on its way through the water
    laid = ends[0], settled(footed(cracked))
    stones = zip((settled(one) for one in footings()), laid)
    for i, (footing, end) in enumerate(stones):
        save(footing if i else wetted(footing, SIZE[1]), f'dress/is-footing-{i}.png')
        save(end, f'dress/is-laid-{i}.png')

    lay_again(f'backdrops/neak-pean/{name}.png' for name in ('decks/npPoolSlab28', 'decks/npIslePedestalA', 'dress/is-laid-0'))


if __name__ == '__main__':
    build()
