"""What masons and time did to the blocks: the lines of a plain moulding, a hole they were lifted by,
strokes of the chisel, cracks, pits and the stains of rain."""
import numpy as np

from bm_kit_rubble_blocks import window


def spot_on(block, across, down, size):
    """A place on a block, in pixels from its middle along its own width and height, in a field that
    wraps."""
    middle, row, _, _, lean = block
    column = middle + across * np.cos(lean) - down * np.sin(lean)
    line = row + across * np.sin(lean) + down * np.cos(lean)

    return int(np.floor(line)) % size[1], int(np.floor(column)) % size[0]


def mark(tones, field, one, spots):
    """Marks on one stone alone: each (across, down, by how much), a tone of its own when over 90."""
    size = tones.shape[::-1]
    for across, down, much in spots:
        spot = spot_on(field['blocks'][one], across, down, size)
        if field['stone'][spot] == one and field['near'][spot] > 0.9:
            tones[spot] = much - 100 if much > 90 else tones[spot] + much


def crack(tones, field, one, random):
    """A dark line that breaks its way in from an upper or a lower edge, one lip of it in the light."""
    wide, tall = field['blocks'][one][2:4]
    x, y = random.uniform(-0.55, 0.55) * wide, -tall
    way, turn = random.uniform(-0.5, 0.5), int(random.choice((-1, 1)))
    spots = []
    for step in range(int(tall * random.uniform(1.1, 2.1))):
        if step % int(random.integers(3, 6)) == 0:
            way = random.uniform(-1.1, 1.1)

        x += way
        spots += [(x + 1, y * turn, 0.9), (x, y * turn, 100.7)]
        y += 1

    mark(tones, field, one, spots)


def moulding(tones, field, one, side):
    """The worn foot of a wall: a groove and a roll along the block's long side."""
    wide, tall = field['blocks'][one][2:4]
    across, down = np.moveaxis(field['place'], -1, 0)
    mine = (field['stone'] == one) & (field['near'] > 1.4) & (np.abs(across) < wide - 1.5)
    far = np.floor(tall + side * down)
    for row, much in ((4, -1.5), (5, 0.9), (8, -1.0), (9, 0.6)):
        # light comes from above: on a lower side a groove's lit lip is under it
        tones[mine & (far == (row if side > 0 else 13 - row))] += much


def lifting_holes(tones, field, one, random):
    """The hole of a peg the block was carried by, near one of its upper corners. Its fellow is worn away:
    two of them level on a pale stone are a pair of eyes."""
    wide, tall = field['blocks'][one][2:4]
    x, y = random.choice((-0.6, 0.5)) * wide, random.uniform(-0.4, -0.1) * tall
    spots = [(x + i, y + j, 100.6) for i in (0, 1) for j in (0, 1)] + [(x + i, y + 2, 1.1) for i in (0, 1)]
    mark(tones, field, one, spots)


def strokes(tones, field, one, random):
    """Slanting strokes of a chisel, a few together."""
    wide, tall = field['blocks'][one][2:4]
    x, y = random.uniform(-0.6, 0.3) * wide, random.uniform(-0.4, 0.4) * tall
    for i in range(int(random.integers(2, 5))):
        mark(tones, field, one, [(x + i * 3 + step, y - step, -0.9) for step in range(int(random.integers(2, 4)))])


def stains(tones, field, one, random):
    """Rain ran down here: narrow dark streaks straight down from the upper edge, whatever the lean."""
    x, y, into = window(field['blocks'][one], tones.shape[::-1], 1)
    mine = field['stone'][into] == one
    columns = np.flatnonzero(mine.any(0))
    for column in random.choice(columns, min(3, len(columns)), replace=False):
        top = int(np.argmax(mine[:, column]))
        for row in range(top + 1, top + int(random.integers(5, 14))):
            if row < len(mine) and mine[row, column]:
                tones[y[row, 0] % len(tones), x[0, column] % tones.shape[1]] -= 0.8


def pits(tones, field, count, random):
    """Holes of a pixel or two, a light one under each."""
    height, width = tones.shape
    rows, columns = np.nonzero((field['near'] > 3) & (tones > 2.5))
    for one in random.integers(0, len(rows), count):
        row, column = rows[one], columns[one]
        for step in range(int(random.integers(1, 3))):
            tones[row, (column + step) % width] -= 1.1
            tones[(row + 1) % height, (column + step) % width] += 0.5


KINDS = dict(crack=crack, holes=lifting_holes, strokes=strokes)


def weathered(tones, field, spec, seed):
    """The great blocks, each with a history of its own; the small stones are only stones."""
    out = tones.copy()
    random = np.random.default_rng(seed)
    first, count = field['first'], len(field['blocks'])
    fates = random.permutation(np.resize(spec['fates'], count - first))
    for one, fate in zip(range(first, count), fates):
        if random.random() < spec['stains']:
            stains(out, field, one, random)

        if fate == 'moulding' and field['blocks'][one][2] > 17:
            moulding(out, field, one, random.choice((-1, 1)))
        elif fate in KINDS:
            KINDS[fate](out, field, one, random)

    pits(out, field, spec['pits'], random)

    return out
