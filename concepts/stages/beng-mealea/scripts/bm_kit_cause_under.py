"""What one sees under the road over the water: the feet of its long blocks, none as deep as the next, and at
every column two stones that step out from it to carry them. Between two columns the water is open, and it throws
its light up on whatever looks down."""
import numpy as np

from bm_kit_ashlar import block


def bracket(wall, seen, corner, hand, room):
    """Two stones laid out from a column one over the other, the lower one shorter. `corner` is the column's side
    and the row of the underside, `hand` the way they step."""
    random = wall.random
    x, y = corner
    look = dict(base=2.35, own=0.3, proud=0.4, light=1.6, wear=0.5)
    first = int(random.integers(11, 17)), int(random.integers(7, 10))
    second = int(random.integers(5, 10)), int(random.integers(5, 9))
    for (wide, tall), top in ((second, y + first[1] - 2), (first, y - 2)):
        tall = min(tall, y + room - top)
        if tall < 3:
            continue

        left = x if hand > 0 else x - wide
        block(wall, (left, top, wide, tall), look)
        columns = np.arange(left, left + wide) % seen.shape[1]
        seen[top:top + tall - 1, columns] = True


def feet(wall, seen, edge):
    """The underside follows the feet of the blocks: down to each block's own joint, or, where the block goes on
    into nothing, broken off at the underside."""
    for x in range(edge.left, edge.right):
        column = x % seen.shape[1]
        names = wall.names[edge.y - 5:edge.y + 5, column]
        mine = int(np.flatnonzero(names == names[0])[-1])
        if mine > 7:
            mine = 4 + int(wall.small[edge.y, column] > 0.3) - int(wall.small[edge.y, column] < -0.5)
            wall.tones[edge.y - 5 + mine, column] = 0.6

        seen[edge.y - 4:edge.y + 6, column] = False
        seen[edge.y - 4:edge.y - 4 + mine, column] = True


def floor_over(ground, edge):
    """The walk line of the floor an underside is of."""
    return max(top.y for top in ground.tops if top.y < edge.y and top.left < edge.right and top.right > edge.left)


def undersides(wall, ground):
    """What is `seen` of the picture under the road, and the glow of the water on it."""
    seen = ground.solid.copy()
    for edge in ground.undersides:
        feet(wall, seen, edge)
        # the game keeps a floor half a block thick four columns clear of its column: nothing would hold them
        if edge.y - floor_over(ground, edge) < 12:
            continue

        room = min(edge.room - 6, 17)
        for end, x, hand in ((edge.ends[0], edge.left, 1), (edge.ends[1], edge.right, -1)):
            if end == 'wall':
                bracket(wall, seen, (x, edge.y), hand, room)

    return seen, glow_on(wall, ground, seen)


def glow_on(wall, ground, seen):
    """The water's light on the lower edges, brighter the nearer the water, broken where a stone is rough."""
    out = np.full(seen.shape, np.nan)
    below = seen & ~np.roll(seen, -1, 0)
    under = np.zeros(seen.shape, bool)
    for edge in ground.undersides:
        columns = np.arange(edge.left, edge.right) % seen.shape[1]
        under[edge.y - 5:edge.y + 16, columns] = True

    rough = wall.bed + wall.small * 0.6
    low = np.arange(seen.shape[0])[:, None] + ground.skip
    tones = 2.9 + np.clip((low - 172) / 9, 0, 1.4)
    mine = below & under & (rough > 0.05)
    out[mine] = np.broadcast_to(tones, seen.shape)[mine]

    return out
