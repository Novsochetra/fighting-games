"""The stones a road asks for, laid by name over a wall's bond: the slabs one walks on, quoins that bond
a wall's end into it, a lintel course on a true bed over every opening. Each knows its own box, so the
painters after it can cut it, light it and wear it as one stone."""
from dataclasses import dataclass, field

import numpy as np

from bm_kit_atlas import CELL
from bm_kit_pass_bond import OPEN

# the rows of the atlas's sides that begin a stone: the quoins behind them begin on the same ones
BEDS = (0, 13)
SIDE_ROWS = 32
# the columns of the atlas's walk line that have a notch in them: a slab ends under one of these
NOTCHES = (3, 17, 31, 44, 55)
RUN = 64
# a wall no wider than this between two openings is a pillar, of stones as wide as itself
PILLAR = 34


@dataclass
class Stones:
    labels: np.ndarray
    kinds: dict = field(default_factory=dict)
    boxes: dict = field(default_factory=dict)

    def lay(self, kind, box):
        """A stone of a kind in its box (left, top, wide, tall), over whatever lay there."""
        name = int(self.labels.max()) + 1
        left, top, wide, tall = box
        columns = np.arange(left, left + wide) % self.labels.shape[1]
        self.labels[max(0, top):top + tall, columns] = name
        self.kinds[name], self.boxes[name] = kind, box

        return name

    def open(self, box):
        left, top, wide, tall = box
        self.labels[max(0, top):top + tall, np.arange(left, left + wide) % self.labels.shape[1]] = OPEN

    def of(self, *kinds):
        return [(name, self.boxes[name]) for name, kind in self.kinds.items() if kind in kinds]


def cut_at_notches(edge, first, sizes, random):
    """The joints of a walk line, each under a notch of the atlas, the slabs as uneven as `sizes` let."""
    spots = [x for x in range(edge.left + 1, edge.right) if (x + first) % RUN in NOTCHES]
    out, last = [edge.left], edge.left
    while edge.right - last > sizes[1]:
        near = [x for x in spots if sizes[0] <= x - last <= sizes[1] and edge.right - x >= sizes[0]]
        if not near:
            break

        last = int(random.choice(near))
        out.append(last)

    return out + [edge.right]


def coping(stones, edge, first, spec, random):
    """The slabs of one walk line, a dark gap two pixels deep under them. Where ground goes up beside it
    the last slab runs a few pixels in under that ground."""
    reach = [int(random.integers(4, 8)) if end == 'wall' else 0 for end in edge.ends]
    cuts = cut_at_notches(edge, first, spec['wide'], random)
    cuts[0], cuts[-1] = cuts[0] - reach[0], cuts[-1] + reach[1]
    out = []
    for left, right in zip(cuts, cuts[1:]):
        tall = int(random.integers(*spec['tall']))
        stones.open((left, edge.y, right - left, tall + spec['gap']))
        out.append(stones.lay('cap', (left, edge.y, right - left - (right != cuts[-1]), tall)))

    return out


def beds_of(side, top):
    """The rows the stones of a side begin on, from `top` to its foot, none a sliver."""
    rows = [y for y in range(top + 1, side.foot) if (y - side.phase) % SIDE_ROWS in BEDS]
    rows = [y for y in rows if y - top > 5 and side.foot - y > 5]

    return [top, *rows, side.foot]


def pillar_width(road, side):
    """How far it is to the air on the other side of the wall that begins at `side`, halfway down it."""
    row = (side.top + side.foot) // 2 // (CELL // 2)
    step = 1 if side.hand == 'l' else -1
    column = side.x // CELL - (side.hand == 'r')
    wide = 0
    while road.is_solid(row, column + step * wide) and wide * CELL <= PILLAR:
        wide += 1

    return wide * CELL


def quoins(stones, road, side, top, random):
    """The end of a wall: stones by turns long and short that go back into its courses, or, in a pillar,
    whole ones; the lowest of a wall that stands on a floor is the longest."""
    beds = beds_of(side, top)
    whole = pillar_width(road, side)
    if whole <= PILLAR and side.hand == 'r':
        return

    turn = int(random.integers(0, 2))
    for i, (first, last) in enumerate(zip(beds, beds[1:])):
        wide = int(random.integers(17, 25)) if (i + turn) % 2 else int(random.integers(10, 14))
        if side.on_floor and last == side.foot and side.foot - side.top > CELL:
            wide = int(random.integers(23, 29))

        wide = whole if whole <= PILLAR else wide
        left = side.x if side.hand == 'l' else side.x - wide
        stones.open((left - (side.hand == 'r'), first, wide + 1, last - first))
        stones.lay('quoin', (left, first, wide, last - first - 1))


def lintel(stones, edge, room, random):
    """The course over an opening: long stones on one true bed, whose ends lie on the walls beside it."""
    tall = min(room, int(random.integers(12, 17)))
    if tall < 6:
        return

    bears = [int(random.integers(9, 20)) if end == 'wall' else 0 for end in edge.ends]
    left, end = edge.left - bears[0], edge.right + bears[1]
    stones.open((left, edge.y - tall, end - left, tall))
    while left < end:
        wide = int(random.integers(21, 47))
        wide = end - left if end - left - wide < 16 else wide
        top = edge.y - tall + 1 + int(random.integers(0, 3)) * (tall > 9)
        stones.lay('lintel', (left, top, wide - (left + wide < end), edge.y - top))
        left += wide
