"""A stair's treads in the passages' ground: each a whole block that goes down to the floor before it, under a slab
of its own that runs in beneath the next tread, so a foot sees where it lands and nothing lies over a dark gap."""
from bm_kit_atlas import HALF

WIDEST = 32
SLAB_TALL = 7
COURSES, BROAD = (11, 9, 14), 26
SHARES = (0.64, 0.3, 0.55)


def is_step(edge):
    """A short tread with ground going up at one end of it and down at the other."""
    return edge.right - edge.left <= WIDEST and sorted(edge.ends) == ['open', 'wall']


def floor_before(road, edge):
    """The walk line below its open end."""
    column = (edge.left // 16 - 1) if edge.ends[0] == 'open' else edge.right // 16
    row = edge.y // HALF
    while not road.is_solid(row, column):
        row += 1

    return row * HALF


def step(stones, road, edge, random):
    """The slab over its riser, both let in under the ground that goes on up."""
    reach = int(random.integers(5, 9))
    left = edge.left - reach * (edge.ends[0] == 'wall')
    wide = edge.right - edge.left + reach
    stones.open((left, edge.y, wide, SLAB_TALL + 1))
    stones.lay('cap', (left, edge.y, wide, SLAB_TALL))
    top, foot = edge.y + SLAB_TALL + 1, floor_before(road, edge) + 24
    rows = courses(top, foot)
    for i, (first, last) in enumerate(zip(rows, rows[1:])):
        longer = 7 * (i > 0)
        box = (left - longer * (edge.ends[0] == 'wall'), first, wide + longer, last - first)
        stones.open(box)
        at = box[0]
        for part in lengths(box[2], i):
            stones.lay('riser', (at, first, part - 1, last - first - 1))
            at += part


def courses(top, foot):
    """The beds of a riser: a middling course, a low one, a tall one, and so on down."""
    out, i = [top], 0
    while foot - out[-1] > COURSES[i % 3] + 6:
        out.append(out[-1] + COURSES[i % 3])
        i += 1

    return [*out, foot]


def lengths(wide, i):
    """Two unequal stones where one would be a plain great square, their joint never over the last course's."""
    if wide < BROAD:
        return [wide]

    first = round(wide * SHARES[i % 3])

    return [first, wide - first]
