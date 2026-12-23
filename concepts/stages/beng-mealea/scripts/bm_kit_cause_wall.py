"""The causeway's masonry: squared blocks in courses of different heights. Whole stretches of a
course have sunk, one block in five goes down through two courses, and some are slipped, split or
without a corner. Courses are laid in steps of eight rows, so a kerb, a foot and a quoin meet one near
its joint."""
import numpy as np

from bm_kit_cause_relief import GAP

STEP = 8
# how tall each course is, in steps
COURSES = (2, 1, 2, 2, 1, 2, 1, 2, 2, 1, 2, 2, 1, 2, 1)
TALLEST = 24


def widths(total, sizes, random):
    """Lengths that fill `total` exactly, no two neighbours alike."""
    while True:
        out = []
        while sum(out) < total:
            size = int(random.integers(sizes[0], sizes[1] + 1))
            if not out or abs(size - out[-1]) > 2:
                out.append(size)

        over = sum(out) - total
        if out[-1] - over >= sizes[0]:
            out[-1] -= over
            return out


def course(top, tall, width, sizes, random):
    left = int(random.integers(0, width))
    boxes = []
    for wide in widths(width, sizes, random):
        boxes.append([left, top, wide, tall])
        left += wide

    return boxes


def halved(boxes, share, random):
    """Some tall blocks are two low ones instead, one on the other."""
    out = []
    for left, top, wide, tall in boxes:
        if tall == 2 * STEP and random.random() < share:
            up = int(random.choice((6, 9, 10)))
            out += [[left, top, wide, up], [left, top + up, wide, tall - up]]
        else:
            out.append([left, top, wide, tall])

    return out


def sunk(boxes, width, random):
    """A stretch of three blocks or so has gone down two or three pixels since it was laid."""
    first, long, deep = random.integers(0, width), random.integers(40, 62), int(random.choice((2, 2, 3)))

    return [[left, top + deep * ((left - first) % width < long), wide, tall] for left, top, wide, tall in boxes]


def bond(width, seed):
    """Every block of the wall as (left, top, wide, tall), the lowest course first."""
    random = np.random.default_rng(seed)
    boxes, top = [], 0
    for steps in COURSES:
        laid_out = course(top, steps * STEP, width, (11, 27) if steps == 2 else (9, 24), random)
        boxes.append(halved(sunk(sunk(laid_out, width, random), width, random), 0.18, random))
        top += steps * STEP

    return [box for row in boxes[::-1] for box in row]


def put(labels, box, name, tilt=0):
    """A block on the map, wrapped round it, one end up to a pixel or two lower than the other."""
    height, width = labels.shape
    left, top, wide, tall = box
    for i in range(wide):
        drop = round(tilt * (i / max(1, wide - 1) - 0.5))
        labels[np.arange(top + drop, top + drop + tall) % height, (left + i) % width] = name


def settled(labels, by=6):
    """What stood on a stretch that sank came down with it: no block floats over a gap."""
    out = labels.copy()
    for _ in range(by):
        out = np.where(out == GAP, np.roll(out, 1, 0), out)

    return out


def without_slivers(labels, least=4):
    """What a deeper block left of its neighbour, if it is too thin to be a stone, joins the block
    on its left."""
    out = labels.copy()
    for row in out:
        starts = np.flatnonzero(row != np.roll(row, 1))
        for start, end in zip(starts, np.roll(starts, -1)):
            wide = (end - start) % len(row)
            if wide < least and row[start] != GAP:
                row[(start + np.arange(wide)) % len(row)] = row[start - 1]

    return out


def deepened(labels, boxes, share, random):
    """One block in so many is a course taller than the rest, and goes down into the next one."""
    for name, (left, top, wide, tall) in enumerate(boxes):
        if random.random() < share and wide > 10:
            put(labels, (left, top, wide, min(TALLEST, tall + 2 * STEP if tall == STEP else tall + STEP)), name)

    return without_slivers(labels)


def laid(size, boxes, seed, slips=0.14, deeper=0.2, chips=0.34):
    """The map of the wall: whole blocks first, then what time did to some of them."""
    width, height = size
    random = np.random.default_rng(seed)
    labels = np.full((height, width), GAP)
    for name, box in enumerate(boxes):
        put(labels, box, name)

    labels = deepened(settled(labels), boxes, deeper, random)

    for name, (left, top, wide, tall) in enumerate(boxes):
        if random.random() < slips and wide > 11:
            put(labels, (left, top, wide, tall), GAP)
            put(labels, (left, top + 1, wide - 1, tall - 1), name, random.choice((-2, 2, 2)))

        if random.random() < chips:
            chipped(labels, (left, top, wide, tall), random)

    return labels


def chipped(labels, box, random):
    """A corner knocked off, up to three pixels of it."""
    height, width = labels.shape
    left, top, wide, tall = box
    deep = int(random.choice((1, 2, 2, 3)))
    right, low = random.random() < 0.5, random.random() < 0.35
    for row in range(deep):
        for i in range(deep - row):
            x = left + wide - 2 - i if right else left + i
            y = top + tall - 2 - row if low else top + row
            labels[y % height, x % width] = GAP
