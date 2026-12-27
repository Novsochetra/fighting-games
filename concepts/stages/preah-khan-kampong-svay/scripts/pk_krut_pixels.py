"""Krut's palette and the pixel work his other scripts share: grow, turn, trim and outline.

A picture here is a grid of palette numbers, 0 where it is clear. Growing and turning go through
an eightfold copy whose diagonals are cut smooth (Scale2x three times), and each new pixel takes the
colour that fills most of it, so nothing is ever mixed: every pixel stays one of the palette's.
"""

import os

import numpy as np
from PIL import Image

NATIVE = os.path.expanduser('~/ComfyUI-Shared/output/preah-khan-pixel/clean/')

NAMES = {
    'out': (12, 10, 30),
    't0': (18, 34, 46), 't1': (30, 56, 64), 't2': (58, 94, 94),
    'r0': (52, 14, 24), 'r1': (84, 18, 24), 'r2': (114, 23, 24), 'r3': (146, 32, 25),
    'r4': (176, 46, 28), 'r5': (204, 68, 34), 'r6': (228, 96, 48), 'r7': (238, 130, 68),
    'g0': (78, 42, 24), 'g1': (126, 68, 30), 'g2': (176, 106, 42), 'g3': (222, 150, 58),
    'g4': (246, 188, 82), 'g5': (251, 220, 130), 'g6': (254, 243, 196),
    # the stone of the guardians as they stand in the court, whose place he takes
    's0': (34, 44, 50), 's1': (48, 60, 60), 's2': (72, 76, 68), 's3': (104, 94, 76),
    's4': (130, 114, 88), 's5': (150, 133, 100), 's6': (178, 158, 114), 's7': (214, 190, 136),
    's8': (246, 220, 154),
}
PALETTE = np.array([(0, 0, 0), *NAMES.values()], np.uint8)
ID = {name: number + 1 for number, name in enumerate(NAMES)}
OUT = ID['out']
FLESH = [ID[name] for name in NAMES if name[0] != 's']
FINE = 8


def nearest(rgb, allowed):
    """The closest palette number to each colour, judged a little more by hue than by light."""
    weights = np.array([0.9, 1.2, 0.7])
    gaps = (rgb[..., None, :].astype(float) - PALETTE[allowed].astype(float)) * weights
    return np.array(allowed)[(gaps ** 2).sum(-1).argmin(-1)]


def load(name, folder=NATIVE, allowed=None):
    pixels = np.array(Image.open(f'{folder}{name}.png').convert('RGBA'))
    grid = nearest(pixels[..., :3], allowed or FLESH)
    grid[pixels[..., 3] == 0] = 0
    return grid


def twice(grid):
    around = np.pad(grid, 1, mode='edge')
    up, left = around[:-2, 1:-1], around[1:-1, :-2]
    right, down = around[1:-1, 2:], around[2:, 1:-1]
    corner = (up != down) & (left != right)
    result = np.zeros((grid.shape[0] * 2, grid.shape[1] * 2), int)
    result[::2, ::2] = np.where(corner & (left == up), left, grid)
    result[::2, 1::2] = np.where(corner & (up == right), right, grid)
    result[1::2, ::2] = np.where(corner & (left == down), left, grid)
    result[1::2, 1::2] = np.where(corner & (down == right), right, grid)
    return result


def eightfold(grid):
    return twice(twice(twice(grid)))


def commonest(samples):
    """The colour most of the last axis holds; clear loses a tie, so thin things keep their width."""
    counts = np.stack([(samples == number).sum(-1) for number in range(len(PALETTE))], -1) * 2
    counts[..., 0] -= 1
    return counts.argmax(-1)


def blocks(fine, size):
    height, width = fine.shape[0] // size, fine.shape[1] // size
    cut = fine[:height * size, :width * size].reshape(height, size, width, size)
    return commonest(cut.transpose(0, 2, 1, 3).reshape(height, width, -1))


def turned(grid, pivot, degrees):
    """The part turned clockwise about its pivot; returns it and the pivot's new place."""
    if abs(degrees) < 0.01:
        return grid, pivot
    fine = eightfold(grid)
    reach = int(np.ceil(np.hypot(*grid.shape))) + 2
    side = np.arange(-reach, reach + 1)
    offsets = (np.arange(4) + 0.5) / 4 - 0.5
    rows, cols, down, across = np.meshgrid(side, side, offsets, offsets, indexing='ij')
    angle = np.radians(degrees)
    x, y = cols + across, rows + down
    from_x = x * np.cos(angle) + y * np.sin(angle) + pivot[0] + 0.5
    from_y = -x * np.sin(angle) + y * np.cos(angle) + pivot[1] + 0.5
    at_x, at_y = np.floor(from_x * FINE).astype(int), np.floor(from_y * FINE).astype(int)
    inside = (at_x >= 0) & (at_y >= 0) & (at_x < fine.shape[1]) & (at_y < fine.shape[0])
    samples = np.where(inside, fine[at_y.clip(0, fine.shape[0] - 1),
                                    at_x.clip(0, fine.shape[1] - 1)], 0)
    return commonest(samples.reshape(len(side), len(side), -1)), (reach, reach)


def noise(*seeds):
    value = np.zeros(np.broadcast(*seeds).shape)
    for number, seed in enumerate(seeds):
        value = value + np.asarray(seed) * (12.9898 + 65.233 * number)
    return np.modf(np.abs(np.sin(value) * 43758.5453))[0]


def neighbours(mask):
    around = np.pad(mask, 1)
    return around[:-2, 1:-1] | around[2:, 1:-1] | around[1:-1, :-2] | around[1:-1, 2:]


def peeled(grid, layers=2):
    """The part without the dark line round it, which is drawn again once it is in place."""
    grid = grid.copy()
    for _ in range(layers):
        rim = (grid == OUT) & neighbours(np.pad(grid, 1) == 0)[1:-1, 1:-1]
        edge = np.zeros_like(rim)
        edge[[0, -1], :] = edge[:, [0, -1]] = True
        grid[(grid == OUT) & (rim | edge)] = 0
    return grid


def whole(grid, least=14):
    """The layer without its loose crumbs: painted islands smaller than `least` pixels."""
    grid, waiting = grid.copy(), grid > 0
    for start in zip(*np.nonzero(grid)):
        if not waiting[start]:
            continue
        island, waiting[start] = [start], False
        for y, x in island:
            for spot in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if 0 <= spot[0] < grid.shape[0] and 0 <= spot[1] < grid.shape[1] and waiting[spot]:
                    waiting[spot] = False
                    island.append(spot)
        if len(island) < least:
            for spot in island:
                grid[spot] = 0
    return grid


def closed(grid, most=12):
    """The picture with its pinholes shut: clear specks inside him, darkened like a crease."""
    clear = np.where(grid == 0, 1, 0)
    return np.where((clear > 0) & (whole(clear, most) == 0), OUT, grid)


def outlined(grid, colour=OUT):
    grid = grid.copy()
    grid[neighbours(grid > 0) & (grid == 0)] = colour
    return grid


def paste(canvas, part, left, top):
    height, width = part.shape
    x0, y0 = max(left, 0), max(top, 0)
    x1, y1 = min(left + width, canvas.shape[1]), min(top + height, canvas.shape[0])
    if x1 <= x0 or y1 <= y0:
        return
    piece = part[y0 - top:y1 - top, x0 - left:x1 - left]
    canvas[y0:y1, x0:x1] = np.where(piece > 0, piece, canvas[y0:y1, x0:x1])


def image(grid):
    pixels = np.zeros(grid.shape + (4,), np.uint8)
    pixels[..., :3] = PALETTE[grid]
    pixels[..., 3] = (grid > 0) * 255
    return Image.fromarray(pixels)


FAMILIES = [[ID[n] for n in NAMES if n[0] == family] for family in 'rgs']


def shaded(grid, steps=1):
    """The same picture some steps down its own ramps (up, for less than none)."""
    table = np.arange(len(PALETTE))
    for family in FAMILIES:
        for place, number in enumerate(family):
            table[number] = family[min(max(place - steps, 0), len(family) - 1)]
    return table[grid]
