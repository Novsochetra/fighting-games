"""What weather does to a dressed face, as a few clear shapes and never a sprinkle: a stain that runs
down, a chip, a spot of lichen."""
import numpy as np

from bm_kit_cause_relief import DOWN, LEFT, RIGHT, UP, rim
from bm_kit_matter import noise

# how a mark changes the tones under it, from its own upper left: one letter a pixel
CHANGE = {'.': 0, '-': -0.9, '=': -1.7, '#': -2.6, '+': 0.9, '*': 1.5}
STAINS = (('---', '---', '.--', '.--', '.-.', '.-.', '.-.'), ('--', '--', '--', '-.', '-.'), ('----', '-.--', '-..-', '...-', '...-'))
CHIPS = (('.==.', '=##-', '+=-.', '.++.'), ('==.', '##=', '+++'), ('.=-', '=#+', '-+.'))
LICHENS = (('.++.', '+**+', '+*++', '.+-.'), ('.++', '+*+', '++.'), ('.++..', '+**++', '+*+*+', '.++-.'), ('+..', '.++', '.+-'))
KINDS = dict(stain=STAINS, chip=CHIPS, lichen=LICHENS)


def shape_of(rows):
    return np.array([[CHANGE[mark] for mark in row] for row in rows])


def boxes_of(labels):
    """Where each stone that lies whole in the picture is: name, first row, first column, tall, wide."""
    for name in range(labels.max() + 1):
        rows, columns = np.nonzero(labels == name)
        if len(rows) and np.ptp(columns) < labels.shape[1] / 2 and np.ptp(rows) < labels.shape[0] / 2:
            yield name, rows.min(), columns.min(), np.ptp(rows) + 1, np.ptp(columns) + 1


def inside_of(labels):
    return np.minimum.reduce([rim(labels, way) for way in (UP, LEFT, DOWN, RIGHT)]) > 1


def stamped(tones, face, shape, spot):
    """A mark on the stone's own face alone: its lit rim and its joints stay as they are."""
    y, x = spot
    tall, wide = shape.shape
    area = tones[y:y + tall, x:x + wide]
    area += np.where(face[y:y + tall, x:x + wide], shape[:area.shape[0], :area.shape[1]], 0)


def spot_for(kind, box, shape, random):
    """A stain starts at the bed over it, the rest where it likes."""
    _, top, left, tall, wide = box
    down, across = tall - shape.shape[0] - 1, wide - shape.shape[1] - 1
    if down < 1 or across < 1:
        return None

    y = 1 if kind == 'stain' else random.integers(1, down + 1)

    return int(top + y), int(left + random.integers(1, across + 1))


def marked(tones, labels, shares, seed, only=None):
    """`shares` is how many stones in one wear each kind; `only` holds it to a few of them."""
    random = np.random.default_rng(seed)
    out, inside = tones.copy(), inside_of(labels)
    for box in boxes_of(labels):
        if only is not None and box[0] not in only:
            continue

        for kind, share in shares.items():
            shape = shape_of(KINDS[kind][random.integers(len(KINDS[kind]))])
            spot = spot_for(kind, box, shape[:, ::-1] if random.random() < 0.5 else shape, random)
            if random.random() < share and spot:
                stamped(out, inside & (labels == box[0]), shape, spot)

    return out


def gathered(labels, spots, least=60):
    """The stones that lie together round each of `spots` (row, column, how many), nearest first, and of
    each lot the farthest: a second stone comes in patches, as it was brought, never one by one."""
    height, width = labels.shape
    boxes = [(name, top + tall / 2, left + wide / 2) for name, top, left, tall, wide in boxes_of(labels) if tall * wide >= least]
    names, middles = np.array([box[0] for box in boxes]), np.array([box[1:] for box in boxes])
    mine, last = [], []
    for row, column, count in spots:
        gaps = np.abs((middles - (row, column) + (height / 2, width / 2)) % (height, width) - (height / 2, width / 2))
        near = names[np.argsort(np.hypot(gaps[:, 0] * 1.4, gaps[:, 1]))[:count]]
        mine += list(near)
        last.append(near[-1])

    return mine, last


def in_other(picture, labels, names, other, half=(), seed=0):
    """The named stones as they are in `other`, a picture of the same wall in another ramp; the `half`
    ones only in patches, where the one stone goes over into the other."""
    out = picture.copy()
    mine = np.isin(labels, names)
    patch = noise(labels.shape[::-1], (6, 5), seed) + noise(labels.shape[::-1], (3, 2.4), seed + 1) * 0.5 < 0
    mine &= ~(np.isin(labels, half) & patch)
    out[mine] = other[mine]

    return out
