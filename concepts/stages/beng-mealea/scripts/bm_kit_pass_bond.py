"""How the gallery's old masonry lies, as a map of labels: squared blocks in courses of many heights.
Whole stretches of a course have settled, a few blocks go down through two courses, a tall one is two
low ones, and some slipped or lost a corner. A lower block always bears the one over it, so a joint
is never wider than the stones left it."""
import numpy as np

from bm_kit_matter import noise

OPEN = -1


def widths(total, sizes, random):
    """Lengths that fill `total` exactly, no two neighbours nearly alike."""
    while True:
        out = []
        while sum(out) < total:
            size = int(random.integers(sizes[0], sizes[1] + 1))
            if not out or abs(size - out[-1]) > 3:
                out.append(size)

        over = sum(out) - total
        if out[-1] - over >= sizes[0]:
            out[-1] -= over
            return out


def settling(width, random):
    """How far each column of a course has gone down: nothing, then a stretch by one or two pixels."""
    down = np.zeros(width, int)
    for _ in range(max(1, width // 260)):
        first, long = int(random.integers(0, width)), int(random.integers(46, 110))
        down[(first + np.arange(long)) % width] += int(random.choice((1, 2, 2, 3)))

    return np.minimum(down, 3)


def sizes_for(tall, spec):
    """A tall course is of long blocks, a low one of long flat ones and short plugs."""
    shortest, longest = spec['wides']

    return (shortest, longest) if tall > 13 else (max(9, shortest - 3), longest + 6)


def course(top, tall, width, spec, random):
    """One course's blocks as (left, top, wide, tall): each level, and as deep as its middle settled."""
    down = settling(width, random)
    left, boxes = int(random.integers(0, width)), []
    for wide in widths(width, sizes_for(tall, spec), random):
        deep = int(down[(left + wide // 2) % width])
        boxes.append((left, top + deep, wide, tall))
        left += wide

    return boxes


def split(box, share, random):
    """A tall block in the place of which lie two, or a low one over two short ones."""
    left, top, wide, tall = box
    if tall < 15 or wide < 12 or random.random() >= share:
        return [box]

    up = int(random.integers(6, tall - 7))
    lower = (left, top + up, wide, tall - up)
    if wide > 22 and random.random() < 0.6:
        cut = int(random.integers(9, wide - 9))
        return [(left, top, wide, up), (left, top + up, cut, tall - up), (left + cut, top + up, wide - cut, tall - up)]

    return [(left, top, wide, up), lower]


def put(labels, box, name, tilt=0):
    """A block on the map, wrapped round it, its far end `tilt` pixels lower."""
    height, width = labels.shape
    left, top, wide, tall = box
    for i in range(wide):
        drop = round(tilt * i / max(1, wide - 1))
        labels[np.arange(top + drop, top + drop + tall) % height, (left + i) % width] = name


def bond(size, courses, spec, seed):
    """The map of a wall. Every course is laid over the one above it, a little taller than its place,
    so what settled leaves no hole; then come the blocks of two courses and the slipped ones."""
    width, height = size
    random = np.random.default_rng(seed)
    labels = np.full((height, width), OPEN)
    boxes, top = [], 0
    for tall in courses:
        for box in course(top, tall, width, spec, random):
            boxes += split(box, spec['split'], random)

        top += tall

    for name, (left, top, wide, tall) in enumerate(boxes):
        put(labels, (left, top, wide, tall + 4), name)

    for name, box in enumerate(boxes):
        moved(labels, box, name, spec, random)

    return hand_cut(without_slivers(labels), seed)


def hand_cut(labels, seed):
    """No edge is ruled: each wanders by a pixel here and there, as a chisel leaves it."""
    height, width = labels.shape
    y, x = np.indices(labels.shape)
    down, across = (noise((width, height), lattice, seed + i) * 0.86 for i, lattice in enumerate(((11, 9), (9, 11))))

    return labels[(y + down.round().astype(int)) % height, (x + across.round().astype(int)) % width]


def moved(labels, box, name, spec, random):
    left, top, wide, tall = box
    chance = random.random()
    if chance < spec['deep'] and wide > 13:
        put(labels, (left, top, wide, tall + int(random.integers(7, 13))), name)
    elif chance < spec['deep'] + spec['slipped'] and wide > 14:
        put(labels, (left, top - 1, wide, tall), OPEN)
        put(labels, (left, top + 1, wide - 1, tall - 1), name, int(random.choice((-1, 1, 2))))


def without_slivers(labels, least=6):
    """What a deeper block left of its neighbour joins the block on its left if it is too thin to be a
    stone; the same upward for one too low."""
    out = labels.copy()
    for turned, few in ((out, least), (out.T, 4)):
        for row in turned:
            starts = np.flatnonzero(row != np.roll(row, 1))
            for start, end in zip(starts, np.roll(starts, -1)):
                wide = (end - start) % len(row)
                if wide < few and row[start] != OPEN:
                    row[(start + np.arange(wide)) % len(row)] = row[start - 1]

    return out
