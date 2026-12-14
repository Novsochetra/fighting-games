"""Lighthouse Hill's rock wall, drawn stone by stone at the game's pixel (round-3 review row 19).

Every cell of a course shares its bands of stones and the joint under each. No joint comes within
four columns of a cell's side and the stones that touch a side share one tone, so the drawer may
lay the cells in any order and a stone simply runs on into the next cell: stones come out 5 to 40
px wide, many two cells wide, and no square repeats as a square. Small stones under the moss,
bigger ones lower, a footing of the biggest at the bottom. The light is the moon's, from the upper
right: a stone's top row and right side are lit, its bottom row and left side in shade.
"""
import numpy as np
from PIL import Image

BLOCK = 16
JOINT = -1
STONE = {
    'joint': (16, 26, 36),
    'body': [(54, 72, 86), (70, 90, 104), (84, 104, 114), (46, 62, 76), (60, 84, 86), (76, 92, 98)],
    'lichen': [(96, 132, 112), (118, 150, 140)],
    'edge': (64, 84, 96),
    'moss': [(24, 78, 72), (42, 112, 90), (72, 142, 106)],
    'root': [(38, 30, 28), (84, 68, 54)],
}
# each course's bands of stones: (first row, joint row)
BANDS = {
    'top': [(10, 15)],
    'fill1': [(0, 6), (7, 15)],
    'fill2': [(0, 15)],
    'deep': [(0, 15)],
}
KEEP = 4


def joint_columns(rng, rows, sparse, width):
    # where a band's upright joints run: never near a side, some cells with none (a long stone)
    choices = ([0, 0, 1] if sparse else [0, 1, 1, 2]) if width == BLOCK else ([0, 1, 1, 2] if sparse else [1, 2, 2, 3])
    count = int(rng.choice(choices))
    if count == 0:
        return []

    starts = sorted(rng.choice(np.arange(KEEP + 1, width - KEEP - 1), size=count, replace=False))
    starts = [x for i, x in enumerate(starts) if i == 0 or x - starts[i - 1] >= 5]

    top, bottom = rows
    columns = []
    for start in starts:
        slope = rng.choice([-1, 0, 0, 1]) / max(1, bottom - top)
        columns.append([int(round(start + slope * (y - top))) for y in range(top, bottom)])

    return columns


def labelled(rng, course, sparse, width):
    # a map of stone ids, JOINT between them; ids under 100 run off the cell's sides
    labels = np.full((BLOCK, width), JOINT)
    tones = {}
    next_id = 100
    for band, rows in enumerate(BANDS[course]):
        top, bottom = rows
        columns = joint_columns(rng, rows, sparse, width)
        for y in range(top, bottom):
            cuts = [column[y - top] for column in columns]
            edges = [0, *cuts, width]
            for piece, (left, right) in enumerate(zip(edges[:-1], [*cuts, width])):
                start = left + (1 if piece else 0)
                inner = 0 < piece < len(cuts)
                labels[y, start:right] = (next_id + piece) if inner else band * 2 + (piece > 0)
        for piece in range(len(columns) + 1):
            tones[next_id + piece] = STONE['body'][int(rng.integers(0, len(STONE['body'])))]
        next_id += 10
        round_corners(labels, rows)

    return labels, tones


def round_corners(labels, rows):
    # a stone's corner at an upright joint is worn round into the joint
    top, bottom = rows
    for y in (top, bottom - 1):
        for x in range(1, labels.shape[1] - 1):
            if labels[y, x] == JOINT and labels[y, x - 1] != JOINT and labels[y, x + 1] != JOINT:
                continue
            if labels[y, x] != JOINT and (labels[y, x - 1] == JOINT or labels[y, x + 1] == JOINT) and bottom - top > 4:
                labels[y, x] = JOINT


def shaded(labels, tones, rng, dark):
    values = np.zeros((*labels.shape, 4))
    values[..., 3] = 255
    values[..., :3] = STONE['joint']
    for y in range(BLOCK):
        for x in range(labels.shape[1]):
            stone = labels[y, x]
            if stone == JOINT:
                continue

            values[y, x, :3] = np.minimum(np.array(tones.get(stone, STONE['edge'])) * dark * light_at(labels, rng, y, x), 255)

    return values


def light_at(labels, rng, y, x):
    stone = labels[y, x]
    above = labels[y - 1, x] if y > 0 else JOINT
    below = labels[y + 1, x] if y < BLOCK - 1 else JOINT
    right = labels[y, x + 1] if x < labels.shape[1] - 1 else stone
    left = labels[y, x - 1] if x > 0 else stone
    if above != stone:
        return 1.6 if right == stone else 1.85
    if right != stone:
        return 1.45
    if below != stone:
        return 0.62
    if left != stone:
        return 0.72

    # the body: lighter near its top, a dither of grain
    grain = rng.random()
    depth = rows_down(labels, y, x)

    return (1.14 - 0.04 * depth) * (1.12 if grain > 0.86 else 0.86 if grain < 0.12 else 1.0)


def rows_down(labels, y, x):
    stone = labels[y, x]
    depth = 0
    while y - depth - 1 >= 0 and labels[y - depth - 1, x] == stone:
        depth += 1

    return depth


def moss_tuft(values, rng, labels):
    # a tuft of moss on a stone's lit top, never at a cell's side
    tops = [(y, x) for y in range(1, BLOCK) for x in range(KEEP, labels.shape[1] - KEEP - 2) if labels[y, x] != JOINT and labels[y - 1, x] == JOINT]
    if not tops:
        return

    y, x = tops[int(rng.integers(0, len(tops)))]
    width = int(rng.integers(2, 5))
    values[y, x:x + width, :3] = STONE['moss'][1]
    values[y, x + width - 1, :3] = STONE['moss'][2]
    values[y - 1, x + 1:x + width, :3] = STONE['moss'][0]


def lichen(values, rng, labels):
    # pale lichen specks on the stones' upper rows, away from the cell's sides
    for y in range(1, BLOCK - 1):
        for x in range(KEEP - 1, labels.shape[1] - KEEP + 1):
            if labels[y, x] != JOINT and labels[y - 1, x] != JOINT and rng.random() < 0.035:
                values[y, x, :3] = STONE['lichen'][int(rng.integers(0, 2))]


def root_hang(values, rng, labels):
    # a short root out of a joint, hanging over the stone under it
    joints = [y for y in range(2, BLOCK - 5) if (labels[y, KEEP:labels.shape[1] - KEEP] == JOINT).any()]
    if not joints:
        return

    y = joints[0]
    x = int(rng.integers(KEEP, labels.shape[1] - KEEP - 1))
    for row in range(y, y + int(rng.integers(3, 6))):
        values[row, x, :3] = STONE['root'][0]
        values[row, x + 1, :3] = STONE['root'][1]
        x = min(labels.shape[1] - KEEP, x + int(rng.choice([0, 0, 1])))


def cell(course, seed, dark=1.0, sparse=False, extras=True, width=BLOCK):
    rng = np.random.default_rng(seed)
    labels, tones = labelled(rng, course, sparse, width)
    values = shaded(labels, tones, rng, dark)
    if extras:
        add_life(values, rng, labels)

    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8))


def add_life(values, rng, labels):
    # lichen, a moss tuft or two and a root out of a joint: a wall the jungle is taking back (two
    # cells to a piece, so each piece may carry more than one); the cracked stones are only in the
    # eight top cells, which fall at random, so no crack repeats along a course (round 4, row 14)
    if rng.random() < 0.7:
        lichen(values, rng, labels)
    for _ in range(labels.shape[1] // BLOCK):
        if rng.random() < 0.6:
            moss_tuft(values, rng, labels)
    if rng.random() < 0.45:
        root_hang(values, rng, labels)


def crack(values, rng, labels, row=BLOCK // 2):
    # a hairline crack down one stone, its right lip catching the moon
    stones = [x for x in range(KEEP + 2, labels.shape[1] - KEEP - 2) if labels[row, x] != JOINT and labels[row, x - 2] == labels[row, x + 2]]
    if not stones:
        return

    x = stones[int(rng.integers(0, len(stones)))]
    stone = labels[row, x]
    for y in range(BLOCK):
        if labels[y, x] != stone:
            continue

        values[y, x, :3] = STONE['joint']
        values[y, x + 1, :3] = np.minimum(values[y, x + 1, :3] * 1.3, 255)
        x = int(np.clip(x + rng.choice([-1, 0, 0, 1]), KEEP, labels.shape[1] - KEEP - 2))


def course_cells(course, seeds, dark=1.0, sparse=False):
    # the drawer lays a hill course two cells at a time (`pairs`): each pair is one piece 32 wide
    # whose stones run across its middle, cut in two
    out = []
    for seed in seeds[::2]:
        # the footing stays calm, no cracks or lichen, so its pieces do not read as a repeat
        piece = cell(course, seed, dark, sparse, extras=course != 'deep', width=BLOCK * 2)
        out += [piece.crop((0, 0, BLOCK, BLOCK)), piece.crop((BLOCK, 0, BLOCK * 2, BLOCK))]

    return out


def topped(top, seed):
    # a painted top keeps its moss (rows 0-9) and stands on the wall's first band of small stones
    rng = np.random.default_rng(seed + 300)
    under = np.asarray(cell('top', seed, extras=False)).astype(float)
    if seed % 3 == 1:
        labels, _ = labelled(np.random.default_rng(seed), 'top', False, BLOCK)
        crack(under, rng, labels, row=12)
    out = np.asarray(top.convert('RGBA')).astype(float).copy()
    out[10:, :, :3] = under[10:, :, :3]
    out[10:, :, 3] = 255
    # the moss's overhang shades the stones' first row
    out[10, :, :3] *= 0.5

    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def quoin(seed, side):
    # a run's end is one tall corner stone a course, the left end in a deeper shade
    rng = np.random.default_rng(seed)
    labels = np.zeros((BLOCK, BLOCK), dtype=int)
    labels[15, :] = JOINT
    if side == 'left':
        labels[:, 0] = JOINT
    else:
        labels[:, 15] = JOINT
    values = shaded(labels, {}, rng, 0.74 if side == 'left' else 1.0)
    # the hill's moon is on the left, so a run's right end, where the wall drops away, keeps no lit
    # line of its own: its edge only turns a step darker (round 9, row 9)
    if side == 'right':
        values[:15, 15, :3] = values[:15, 14, :3] * 0.7

    return Image.fromarray(np.clip(values, 0, 255).astype(np.uint8))


def sheet():
    # a preview: each course's cells laid in a shuffled order, the way the drawer lays them
    rng = np.random.default_rng(7)
    rows = [course_cells('fill1', list(range(4))), course_cells('fill2', list(range(10, 14))), course_cells('deep', list(range(20, 28)), 0.82, True)]
    out = Image.new('RGBA', (BLOCK * 24, BLOCK * 3))
    for r, row in enumerate(rows):
        for c in range(24):
            out.paste(row[int(rng.integers(0, len(row)))], (c * BLOCK, r * BLOCK))

    return out
