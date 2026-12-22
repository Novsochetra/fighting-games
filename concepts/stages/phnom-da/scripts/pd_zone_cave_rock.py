"""Rock for the Cave's own layers and pieces: a wall of layered stones in any shape, its top under
flowstone and its underside hung with drips, on the ramp of how far away it stands."""
import numpy as np

from pd_kit_drips import lobes, spikes
from pd_kit_matter import calmed, cells, noise, paint, ramp, shaded

# (rock, flowstone): far things cool and flat, near ones warmer, down to the tile kit's own; the far
# flowstone as grey as its rock, so it never reads as snow or ice through a hollow
FAR = (ramp('#1f2235', '#282d44', '#333b55', '#424d68', '#54627c', '#6d7d91', '#90a2ac'),
       ramp('#33334a', '#434459', '#545669', '#666a7a', '#7a7f8b', '#8d929a'))
NEAR = (ramp('#25222d', '#322f3b', '#434049', '#57535a', '#6d6869', '#878179', '#a49d8d'),
        ramp('#3a353d', '#4c464b', '#625b5d', '#787069', '#8d8476', '#a09683'))

STONES = dict(base=2.5, joint=0.5, joint_tone=0.6, round=1.0, own=0.35, rough=0.4, broad=0.6, edge=0.6,
              faint=0.3)


def line(width, points):
    """A row for every column, eased between `(x, row)` points."""
    xs, rows = zip(*points)

    return np.interp(np.arange(width), xs, rows)


def ragged(rows, seed, by=2.0, grain=9):
    """The line broken as stone breaks: small steps, no two alike."""
    wave = noise((len(rows), 8), (grain, 8), seed)[0] + 0.6 * noise((len(rows), 8), (grain / 3, 8), seed + 1)[0]

    return np.round(rows + wave * by).astype(int)


def wall(size, stone=(21, 9), seed=3, spec=STONES):
    """Tones of a wall of layered stones, `size` across and down: a sheet of them that wraps, so big
    that no stone is on a screen twice."""
    across, down = min(size[0], 400), min(size[1], 144)
    tones = shaded(cells((across, down), stone, seed, sizes=0.5, warp=2.4), spec)

    return tones[np.arange(size[1]) % down][:, np.arange(size[0]) % across]


def mass(size, tops, feet):
    """Where the rock is: under `tops`, over `feet`, column by column."""
    rows = np.arange(size[1])[:, None]

    return (rows >= tops[None]) & (rows < feet[None])


def rounded(tones, solid, by=1.6, reach=7):
    """Rock turns away at its sides: lit on its left edge, dark on its right."""
    height, width = solid.shape
    out = tones.copy()
    for row in range(height):
        there = np.flatnonzero(solid[row])
        for run in np.split(there, np.flatnonzero(np.diff(there) > 1) + 1) if len(there) else []:
            if len(run) == width:
                continue

            near = np.arange(len(run))
            left = np.clip(1 - near / reach, 0, 1) * (run[0] > 0)
            right = np.clip(1 - near[::-1] / (reach * 1.8), 0, 1) * (run[-1] < width - 1)
            out[row, run] += left * by * 0.5 - right * by

    return out


def hang(pixels, feet, looks, seed, share=1.0):
    """Drips under every column of `feet` that ends in the air, `share` of their full length."""
    height, width = pixels.shape[:2]
    rock, cream = spikes((max(width, 64), 32), seed)
    strip = paint(rock, looks[0])
    front = paint(cream, looks[1])
    strip[front[..., 3] > 0] = front[front[..., 3] > 0]
    skip = round(32 * (1 - share))
    for x in np.flatnonzero((feet > 0) & (feet < height)):
        tail = strip[skip:, x % strip.shape[1]] if skip else strip[4:, x % strip.shape[1]]
        top = feet[x] - 2
        rows = min(len(tail), height - top)
        kept = tail[:rows, 3] > 0
        pixels[top:top + rows, x][kept] = tail[:rows][kept]

    return pixels


def skin(width, seed):
    """The kit's flowstone skin, as wide as a layer: the walk line is its row 16."""
    long, across = lobes(width, np.random.default_rng(seed), False)
    brow = np.maximum(noise((width, 8), (10, 8), seed + 2)[0] * 0.9 + 0.5, 0).round().astype(int)
    bands = noise((width, 32), (9, 2.2), seed + 5)
    out = np.full((32, width), np.nan)
    for x in range(width):
        top, foot = 16 - brow[x], 16 + int(round(long[x]))
        rows = np.arange(top, foot)
        depth = np.maximum(0, rows - 17) / 7
        out[rows, x] = 4 - 1.5 * depth + bands[rows, x] * 0.9 - (rows > 17) * across[x] * 0.9
        out[top, x] = 5
        out[foot - 1, x] = min(out[foot - 1, x] - 1, 1.2)

    return out


def crown(pixels, tops, looks, seed):
    """Flowstone run over the top of the rock, column by column."""
    height, width = pixels.shape[:2]
    cream = paint(skin(width, seed), looks[1])
    for x in range(width):
        for row in range(cream.shape[0]):
            at = tops[x] - 16 + row
            if 0 <= at < height and cream[row, x, 3]:
                pixels[at, x] = cream[row, x]

    return pixels


def rock(size, tops, feet, looks, seed, stone=(21, 9), shade=None):
    """A piece of rock between two lines, on its ramp; `shade` is added to its tones."""
    solid = mass(size, tops, feet)
    tones = rounded(wall(size, stone, seed), solid)
    tones = calmed(tones + (0 if shade is None else shade))
    pixels = paint(np.where(solid, np.maximum(tones, 0), np.nan), looks[0])

    return pixels, solid
