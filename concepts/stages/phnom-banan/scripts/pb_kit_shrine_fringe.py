"""What hangs under the Shrine Cave's roofs and ledges (`fringe-pb-shrine`): curtains of flowstone and
stalactites in groups, old dark ones behind and pale wet ones before, with calm gaps between them."""
import numpy as np

from pb_kit_cave_flow import folds
from pb_kit_cave_matter import line, noise, paint, stacked

WIDE, TALL = 432, 46
# (middle, half its width, how far down it may reach) of each group; what lies between hangs low
GROUPS = ((26, 22, 37), (74, 12, 16), (112, 24, 44), (163, 10, 13), (196, 19, 34), (243, 30, 42), (290, 9, 12), (322, 17, 39), (366, 13, 22),
          (404, 16, 43))


def reach():
    """How far down the group over each column lets it hang, 0 to 46."""
    x = np.arange(WIDE)
    out = np.full(WIDE, 8.0)
    for middle, half, down in GROUPS:
        far = np.abs((x - middle + WIDE / 2) % WIDE - WIDE / 2)
        out = np.maximum(out, down * np.clip(1 - (far / (half * 1.2)) ** 2, 0, 1) ** 0.6)

    return out


def spike(tones, x, long, half, base, random):
    """One stalactite: a root that swells out of the rock, straight sides, a tip a pixel wide, ringed,
    lit along its left."""
    lean, rings = random.uniform(-0.8, 0.8), random.uniform(3, 6)
    root = random.uniform(2.5, 5)
    for y in range(random.integers(0, 3), min(TALL, int(long))):
        share = y / long
        wide = half * (1 - share) ** 0.85 + 0.45 + half * 0.7 * max(0, 1 - abs(y - root) / 4)
        wide *= min(1, (y + 1.5) / root)
        middle = x + lean * share
        for column in range(int(np.floor(middle - wide)), int(np.ceil(middle + wide)) + 1):
            across = (column + 0.5 - middle) / wide
            if abs(across) <= 1:
                shade = np.interp(across, (-1, -0.45, 0.1, 0.55, 1), (0.6, 0.9, 0, -1.3, -2.4))
                tones[y, column % WIDE] = base + shade - share * 0.7 - 0.4 * np.sin(y / rings * 6.28) * (half > 2)


def rows_of(deep, seed, spec):
    """One rank of stalactites: at uneven steps, never longer than their group lets them."""
    random = np.random.default_rng(seed)
    tones, x = np.full((TALL, WIDE), np.nan), random.uniform(0, 6)
    while x < WIDE:
        far = deep[int(x) % WIDE]
        long = far * random.uniform(*spec['longs'])
        if long > spec['least'] and random.random() < spec['often']:
            spike(tones, x, long, random.uniform(*spec['halves']) * (0.6 + long / 44), spec['base'] + random.normal(0, 0.25), random)
        x += random.uniform(*spec['apart'])

    return tones


def brow(deep, seed):
    """The rock they grow from: the wall's own folds, that sink into the dark and end in short teeth. Its
    first rows are ragged, so it has no edge of its own against the wall over it."""
    down = 6 + folds(WIDE, seed, (3, 4, 6, 8)) * (deep * 0.36) + line(WIDE, 3, seed + 1) * 1.6
    rows = np.arange(TALL)[:, None]
    start = (2.2 + line(WIDE, 4, seed + 4) * 2.6 + line(WIDE, 17, seed + 5) * 1.5).clip(0, 4)
    lean = np.clip((np.roll(down, -1) - np.roll(down, 1)) * 0.45, -1.2, 1.2)
    streaks = noise((WIDE, TALL), (3, 24), seed + 2) * 1.0 + line(WIDE, 12, seed + 6)[None] * 0.6
    tones = np.interp(rows / down[None], (0, 0.3, 0.6, 0.85, 1), (4.0, 3.6, 2.3, 1.1, 0.4)) + lean[None] * 0.6 + streaks

    return np.where((rows >= start[None]) & (rows < down[None]), tones, np.nan)


def hanging():
    from pb_kit_shrine import CREAM, PALE, SHADE, WET

    deep = reach()
    back = rows_of(deep, 5, dict(longs=(0.55, 1.0), least=6, often=0.95, halves=(2, 3.6), apart=(3, 9), base=0.9))
    middle = rows_of(deep, 8, dict(longs=(0.4, 0.95), least=8, often=0.75, halves=(1.8, 4), apart=(6, 16), base=2.9))
    front = rows_of(deep, 14, dict(longs=(0.5, 1.02), least=10, often=0.7, halves=(1.6, 3.4), apart=(12, 34), base=5.9))
    straws = rows_of(deep, 21, dict(longs=(0.45, 0.9), least=9, often=0.5, halves=(0.2, 0.5), apart=(9, 30), base=5.4))

    drops = np.full((TALL, WIDE), np.nan)
    for x in np.random.default_rng(3).choice(WIDE, 160, False):
        ys = np.flatnonzero(~np.isnan(front[:, x]))
        if len(ys) > 18 and ys[-1] + 1 < TALL:
            drops[ys[-1] + 1, x] = 2

    return stacked(paint(back, PALE), paint(brow(deep, 31), PALE), paint(middle, PALE), paint(straws, CREAM), paint(front, CREAM), paint(drops, WET))
