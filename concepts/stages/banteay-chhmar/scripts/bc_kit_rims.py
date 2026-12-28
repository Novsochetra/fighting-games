"""The stones along a kit's open edges: whole ones set in a row, worn and uneven, so an edge laid over
the wall reads as stones that stand in front of it and never as a ruled strip. The inside of every
piece is clear: the wall itself runs on under it."""
import numpy as np

from bc_kit_light import lit
from bc_kit_rubble import worn
from bc_kit_tones import around, lay, paint

CELL = 16
# the wall is laid this far short of an open side, so nothing but a stone may show there
INSET = 4


def stone_in(labels, box, number, spec, random):
    """One rounded stone with a wobble, never twice the same; rows go round, columns do not."""
    left, top, right, bottom = box
    height, width = labels.shape
    y, x = np.mgrid[top:bottom, left:right]
    across = (x + 0.5 - left) / (right - left) * 2 - 1
    down = (y + 0.5 - top) / (bottom - top) * 2 - 1
    angle = np.arctan2(down, across)
    turns = random.uniform(0, 2 * np.pi, 2)
    wobble = spec.get('wobble', 0.08) * (np.sin(2 * angle + turns[0]) + np.sin(3 * angle + turns[1]))
    power = spec.get('square', 3.4)
    inside = (np.abs(across) ** power + np.abs(down) ** power) ** (1 / power) < 1.02 + wobble
    rows, columns = (y % height)[inside], x[inside]
    held = (columns >= 0) & (columns < width)
    labels[rows[held], columns[held]] = number


def filled(length, sizes, random):
    """Random lengths from `sizes` that fill `length` exactly, big and small by turns more than not."""
    least, most = sizes
    while True:
        out = []
        while length - sum(out) > most:
            low = least if not out or out[-1] * 2 > least + most else (least + most) // 2
            out.append(int(random.integers(low, most + 1)))
        if length - sum(out) >= least:
            return [*out, length - sum(out)]


def veil(shape, alphas, colour):
    out = np.zeros((*shape, 4), np.uint8)
    out[..., :3] = colour
    out[..., 3] = np.broadcast_to(np.asarray(alphas, float), shape).round()

    return out


def turned(shape, hand, stone):
    """The wall turns from the light toward its right edge and takes a little of it on its left."""
    across = np.arange(shape[1])[None]
    if hand == 'l':
        return veil(shape, np.select([across < INSET, across < 7, across < 10], [0, 40, 20], 0), stone['glow'])

    near = shape[1] - 1 - across

    return veil(shape, np.select([near < INSET, near < 8, near < 11, near < 14], [0, 110, 70, 34], 0), stone['shade'])


def beside(solid):
    """Next to a stone; unlike the wall, an edge does not go round sideways or from its foot to its top."""
    return around(np.pad(solid, 1)).any(0)[1:-1, 1:-1]


def covered(labels, hand):
    """What of an edge is painted: its stones, the joint round them, and the strip the wall leaves bare."""
    solid = labels > 0
    near = np.arange(labels.shape[1])[None] if hand == 'l' else labels.shape[1] - 1 - np.arange(labels.shape[1])[None]
    joint = beside(solid) & (near >= INSET - 1)

    return solid | joint | ((near >= INSET) & (near < INSET + 3))


def edge(stone, hand, talls, seed, loose=(0, 0, 1, 1, 2, 3)):
    """A run of edge stones one over the other, `talls` their heights, as a picture 16 wide."""
    random = np.random.default_rng(seed)
    spec = stone['side']
    labels = np.zeros((sum(talls), CELL * 2), int)
    top = 0
    for number, tall in enumerate(talls, 1):
        deep = int(random.integers(spec['deep'][0], spec['deep'][1] + 1))
        sunk = int(random.choice(loose))
        left = sunk if hand == 'l' else CELL - sunk - deep
        stone_in(labels, (left, top, left + deep, top + tall), number, spec, random)
        top += tall

    labels = worn(labels, spec.get('worn', 1), 4)
    light = {**stone['light'], 'body': stone['light']['body'] + spec['lit' if hand == 'l' else 'dim'], 'broad': 0}
    tones = lit(labels, light, seed + 1)[:, :CELL]
    labels = labels[:, :CELL]
    if hand == 'r':
        open_side = (labels > 0) & (np.roll(np.pad(labels, ((0, 0), (0, 1))), -1, 1)[:, :CELL] == 0)
        tones = np.where(open_side & (np.arange(CELL)[None] > 9), 0, tones)

    return lay(turned(tones.shape, hand, stone), paint(np.where(covered(labels, hand), tones, np.nan), stone['colours']))


def sides(stone, seed):
    """128 rows of each side, going round, so eight cells pass before an edge stone comes back."""
    out = {}
    for step, hand in enumerate('lr'):
        random = np.random.default_rng(seed + step)
        out[hand] = edge(stone, hand, filled(CELL * 8, stone['side']['tall'], random), seed + 11 * step + 3)

    return out


def corners(stone, seed):
    """The stones a corner stands on: each ends on its own cell, as any part of a side may follow."""
    talls = stone.get('corner', dict(tl=(9, 7), tr=(16,), bl=(6, 10), br=(16,)))

    return {name: edge(stone, name[1], rows, seed + 5 * i, (0, 0, 1)) for i, (name, rows) in enumerate(talls.items())}


def feet(stone, width, seed):
    """The last course over the air, in the shade, some of its stones a pixel or three short."""
    random = np.random.default_rng(seed)
    spec = stone['foot']
    labels, x = np.zeros((CELL * 2, width), int), 0
    for number, wide in enumerate(filled(width, spec['wide'], random), 1):
        short, tall = int(random.choice((0, 0, 1, 2, 3))), int(random.integers(spec['tall'][0], spec['tall'][1] + 1))
        stone_in(labels, (x, CELL - short - tall, x + wide, CELL - short), number, spec, random)
        x += wide

    tones = lit(labels, {**stone['light'], 'body': stone['light']['body'] - spec['dim'], 'broad': 0}, seed + 1)[:CELL]
    labels = labels[:CELL]
    solid = labels > 0
    rows = np.arange(CELL)[:, None]
    held = solid | (beside(solid) & (rows <= CELL - INSET)) | ((rows > 8) & (rows < CELL - INSET))
    under = np.select([rows >= 12, rows >= 8, rows >= 5], [0, 110, 55], 0)

    return lay(veil((CELL, width), under, stone['shade']), paint(np.where(held, tones, np.nan), stone['colours']))
