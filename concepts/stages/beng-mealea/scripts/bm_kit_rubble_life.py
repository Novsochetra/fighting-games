"""What lives on the wall of blocks: ferns of four kinds rooted in the joints, orange leaves that fell on the
stones and stayed, pale lichen on the greatest faces."""
import numpy as np

from bm_kit_matter import noise
from bm_kit_rubble_blocks import window

# four ferns, none like another: the fronds of each, those behind first, as (which way, how far out, how high it
# rises, how far down its tip hangs)
FERNS = (
    ((1, 0.35, 0.9, 0), (-1, 1.35, 0.35, 0.4), (-1, 0.95, 0.85, 0.15), (-1, 0.5, 1.15, 0)),
    ((-1, 0.4, 0.8, 0), (1, 0.7, 1.0, 0.1), (1, 1.45, 0.45, 0.75), (1, 1.05, 0.75, 0.35)),
    ((-1, 1.15, 0.8, 0.3), (1, 1.3, 0.6, 0.45), (1, 0.3, 1.35, 0)),
    ((-1, 0.8, 0.6, 0), (1, 0.85, 0.7, 0.1)),
)
REACH = (13, 14, 15, 7)
# drifts of fallen leaves: a digit is a step of the leaves' ramp
DRIFTS = (('....45...55..', '.55443.44543.', '4433344433343', '.22.222.222..'), ('..55....', '.4445.5.', '43334434', '.22.222.'))


def frond(tones, root, way, reach, light, dark):
    """One frond: a rib that rises, bends over and hangs, broad in its middle, lit along its back, its lower
    edge cut into leaflets, with the dark it throws under it."""
    x, foot = root
    hand, out, up, hangs = way
    long = int(reach * (1.1 + hangs * 0.6))
    for step in range(long):
        share = step / long
        column = int(round(x + hand * out * reach * share))
        row = int(round(foot - up * reach * np.sin(share * 2.5) + hangs * reach * share ** 3))
        broad = round(3.4 * np.sin(np.pi * min(1, share * 0.85 + 0.12))) - (step % 3 == 2)
        stroke = [light + (0.8 if share > 0.4 else 0) - (hand > 0) * 0.3, *(light - 0.9 - down * 0.6 for down in range(broad - 1)), dark]
        for down, tone in enumerate(stroke):
            tones[(row + down) % len(tones), column % tones.shape[1]] = tone


def fern(tones, x, foot, kind, light=3.6, dark=0.3):
    """A fern of one of the four kinds, the fronds behind a step and a half darker, so it stands clear of the
    moss it grows in."""
    ways = FERNS[kind]
    for i, way in enumerate(ways):
        frond(tones, (x, foot), way, REACH[kind], light - (1.4 if i < len(ways) // 2 else 0), dark)


def crests(field, least=9):
    """The upper edges of the great blocks, as (block, its columns, the row of each)."""
    size = field['stone'].shape[::-1]
    out = []
    for one in range(field['first'], len(field['blocks'])):
        x, y, into = window(field['blocks'][one], size, 1)
        mine = field['stone'][into] == one
        columns = np.flatnonzero(mine.sum(0) > least)
        if len(columns) > 14:
            out.append((one, x[0, columns] % size[0], y[mine[:, columns].argmax(0), 0] % size[1]))

    return out


def dropped(tones, shape, spot, lift=0):
    row, column = spot
    for down, line in enumerate(shape):
        for across, mark in enumerate(line):
            if mark != '.':
                tones[(row - len(shape) + 1 + down) % len(tones), (column + across) % tones.shape[1]] = float(mark) - lift


def lichen(field, count, seed):
    """How much lighter lichen makes a face: rounds of dots, thick in the middle, that hold to one plane."""
    random = np.random.default_rng(seed)
    height, width = field['stone'].shape
    dots = noise((width, height), (1.7, 1.7), seed)
    out = np.zeros((height, width))
    broad = [one for one, columns, _ in crests(field, 12) if len(columns) > 22]
    y, x = np.mgrid[0:height, 0:width]
    for one in random.permutation(broad)[:count]:
        middle, row, wide, tall, _ = field['blocks'][one]
        for _ in range(int(random.integers(2, 4))):
            spot = middle + random.uniform(-0.6, 0.35) * wide, row + random.uniform(-0.4, 0.2) * tall
            across, down = np.abs(x - spot[0] % width), np.abs(y - spot[1] % height)
            far = np.hypot(np.minimum(across, width - across), np.minimum(down, height - down) * 1.2) / random.uniform(2.6, 4.6)
            mine = (field['stone'] == one) & (field['near'] > 2) & (far < 1)
            out[mine & (dots > far * 0.9 - 0.45)] = 1.1

    return out
