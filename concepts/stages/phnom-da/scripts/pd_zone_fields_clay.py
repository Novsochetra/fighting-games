"""The skin of the fields' washed-out clay: its clods, where the light takes them, the water's mark, and
what grows and hangs on them."""
import numpy as np

from pd_kit_fields import CLAY, FILL, ROOT, STRAW
from pd_kit_matter import cells, noise, paint, shaded
from pd_zone_fields_kit import MOSS

CLAY_DARK = CLAY[0]


def body_tones(width, height, seed):
    field = cells((max(width, 16), max(height, 16)), (9, 6), seed, sizes=0.5, warp=2.2)
    tones = shaded(field, {**FILL, 'base': 2.7, 'patch': (14, 10)})

    return tones[:height, :width]


def lit_edges(tones, left, right):
    """Lit down the left, turned from the light down the right, each clod's top lit where it steps
    out and a shade under each where it steps in."""
    for row in range(tones.shape[0]):
        start, end = left[row], min(right[row], tones.shape[1])
        tones[row, start:start + 2] += (1.1, 0.5)
        tones[row, end - 3:end] -= (0.3, 0.7, 1.3)
        if row and left[row] < left[row - 1]:
            tones[row, left[row]:left[row - 1] + 1] += 1.2
        if row and left[row] > left[row - 1]:
            tones[row:row + 2, left[row]:left[row] + 3] -= 0.9
        if row and right[row] > right[row - 1]:
            tones[row, right[row - 1] - 1:right[row]] += 0.6
        if row and right[row] < right[row - 1]:
            tones[row:row + 2, right[row] - 3:right[row]] -= 1.0

    return tones


def wet(tones, mark, seed):
    """Darker under the water's highest mark, a pale silt line on it."""
    height, width = tones.shape
    tones[mark:] -= 0.8
    sheen = noise((max(width, 16), 16), (3, 2), seed)[0, :width] > 0.1
    tones[mark, sheen] += 1.4

    return tones


def ragged_top(mask, seed):
    """The top is a crack in the clay, not a ruled line: a row or two higher or lower here and there."""
    random = np.random.default_rng(seed)
    for column in range(mask.shape[1]):
        mask[: int(random.choice((0, 0, 1, 1, 2))), column] = False

    return mask


def roots(pixels, spots, seed):
    """Two or three forked strands down the face, of different lengths."""
    random = np.random.default_rng(seed)
    for x, long in spots:
        strands = [(float(x), 0.0, long)]
        while strands:
            x0, y0, left = strands.pop()
            for _ in range(int(left)):
                y0 += 1
                x0 += random.choice((-0.5, 0, 0, 0.4))
                row, column = int(y0), int(round(x0))
                if not (0 <= row < pixels.shape[0] and 0 <= column < pixels.shape[1]) or pixels[row, column, 3] == 0:
                    break
                pixels[row, column, :3] = ROOT[1 if left > 6 else 2]
                left -= 1
                if left > 5 and random.random() < 0.09:
                    strands.append((x0 + random.choice((-1, 1)), y0, left * 0.6))

    return pixels


def ringed_dark(pixels, joined=6):
    """The clay's darkest tone round its outside, none along its top (`joined` rows), where it goes on
    into the dike, nor under the water at its foot."""
    solid = pixels[..., 3] > 0
    padded = np.pad(solid, 1)
    above = padded[:-2, 1:-1].copy()
    above[:joined] = True
    inside = above & padded[2:, 1:-1] & padded[1:-1, :-2] & padded[1:-1, 2:]
    edge = solid & ~inside
    edge[:2] = False
    edge[-1] = False
    pixels[edge, :3] = CLAY_DARK

    return pixels


def flecks(pixels, mask, seed, count=9):
    random = np.random.default_rng(seed)
    ys, xs = np.nonzero(mask)
    for i in random.choice(len(ys), min(count, len(ys)), replace=False):
        y, x = ys[i], xs[i]
        long = int(random.integers(2, 4))
        for step in range(long):
            if x + step < pixels.shape[1] and mask[y, x + step]:
                pixels[y, x + step, :3] = STRAW[int(random.integers(0, 2))]

    return pixels


def mossed(pixels, mark, seed, patches=3):
    """Moss about the water's mark: it takes in the joints of the clay and spreads from there, thick in
    one place, thin threads in others, its edge as broken as the clay's own."""
    random = np.random.default_rng(seed)
    height, width = pixels.shape[:2]
    size = (max(width, 16), max(height, 16))
    y, x = np.mgrid[0:height, 0:width]
    fine, broad = (noise(size, lattice, seed + index)[:height, :width] for index, lattice in enumerate(((2, 2), (6, 4))))
    dark = pixels[..., :3].sum(-1) < 250
    columns = np.flatnonzero(pixels[mark, :, 3])
    for i, spot in enumerate(random.permutation(np.linspace(columns[0] + 2, columns[-1] - 3, patches))):
        across, tall, row = (11, 7, mark - 1) if i == 0 else (7, 4, mark + random.choice((-8, -5, 4, 6)))
        near = ((x - spot) / across) ** 2 + ((y - row) / tall) ** 2
        grows = (near + fine * 0.55 + broad * 0.45 - dark * 0.35 < 0.42) & (pixels[..., 3] > 0)
        pixels[grows] = paint(1.9 - (y - row) * 0.12 + fine * 1.1 - dark * 0.7, MOSS)[grows]

    return pixels


def runnels(tones, mask, mark, seed):
    """Where the rain ran down the face: thin grooves, lit on their left, wandering as they go."""
    random = np.random.default_rng(seed)
    height, width = tones.shape
    columns = np.flatnonzero(mask[mark // 2])
    for x in random.choice(columns[2:-3], min(4, max(0, len(columns) - 5)), replace=False):
        x = float(x)
        for row in range(int(random.integers(2, 10)), mark - int(random.integers(0, 6))):
            x += random.choice((-1, 0, 0, 0, 0, 1)) * 0.6
            column = int(round(x))
            if mask[row, column - 1:column + 1].all():
                tones[row, column] -= 1.0
                tones[row, column - 1] += 0.45

    return tones


def shape_mask(width, left, right):
    columns = np.arange(width)[None]

    return (columns >= left[:, None]) & (columns < right[:, None])
