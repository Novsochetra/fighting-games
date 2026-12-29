"""The edges of the slate kit: broken stones along every top, pale guano over some of them; beds that end
out and in down a side; an underside of split stone. Each is a patch of small slate cut to a jagged
line, lit cold along what faces the upper left and dark along what does not."""
import numpy as np

from pb_kit_cave_matter import line, noise
from pb_kit_cave_slate import bedded, pieces, shaded

CELL, HALF, WALK = 16, 8, 16
# how the rows of a side fall into beds, one after the other
LEDGES = (5, 9, 4, 12, 7, 3, 8, 11, 5, 14, 6, 4, 10, 7, 9, 14)
SMALL = dict(slant=-9, spread=12, thick=(3, 4, 5, 7), lengths=(7, 20), base=3.6, own=0.4, body=0.45)

# a side is seen down a whole pillar, so its stones are larger and quieter
FLANK = dict(slant=-7, spread=9, thick=(5, 7, 10, 13), lengths=(12, 30), base=3.4, own=0.3, body=0.3)


def chips(size, stone, seed, spec=SMALL):
    """A patch of small broken slate, wrapping both ways: its tones, and one number for each stone."""
    width, height = size
    one = pieces(size, max(3, round(width * height / (stone[0] * stone[1]))), seed, 1.25, 1.6)
    scaled = {**one, 'x': one['x'], 'y': one['y']}
    tones, _ = shaded(scaled, bedded(scaled, spec), spec, seed + 1)
    # small stones are small bodies: the light turns over them within a few pixels
    turn = np.clip((one['x'] / stone[0] * -0.55 + one['y'] / stone[1] * -0.835) * 2.4, -1, 1)

    return tones + turn * 0.8 - np.where(one['gap'] < 0.8, 1.6, 0), one['piece']


def jagged(length, seed, runs=(3, 4, 6, 9, 13), rise=(0.3, 1.5), wrap=True):
    """A line that goes up and down in straight slants of every length, from about -1 to 1."""
    random = np.random.default_rng(seed)
    out, at, way = [0.0], 0.0, 1
    while len(out) < length:
        run = int(random.choice(runs))
        way = -1 if at > 0.9 else 1 if at < -0.9 else random.choice((-1, 1))
        slope = way * random.uniform(*rise) / 6
        out += [float(np.clip(at + slope * (i + 1), -1.4, 1.4)) for i in range(run)]
        at = out[-1]
    out = np.array(out[:length])

    return out - np.linspace(0, out[-1] - out[0], length) if wrap else out


def rubble_top(width, seed, ends='', deep=(9.5, 3)):
    """The stones along a top on 32 rows, the walk line on row 16, and the dark they stand on. Gives
    back which stone each pixel is of too."""
    sheet = max(width, 64)
    tones, stone = chips((sheet, 32), (17, 13), seed)
    tones, stone = tones[:, :width].copy(), stone[:, :width]
    down = (deep[0] + jagged(sheet, seed + 3)[:width] * deep[1]).round().astype(int)
    rows = np.arange(32)[:, None] - WALK
    up = down[None] - 1 - rows
    edge = 7.0 + line(width, 7, seed + 4) * 0.7

    tones += np.interp(rows, (0, 2, 5, 9), (1.4, 0.9, 0.3, 0)) - np.interp(up, (0, 1, 3), (1.7, 0.8, 0))
    tones = np.where(rows == 0, edge[None], np.where(rows == 1, np.maximum(tones, 4.6), tones))
    tones = np.where((rows >= 0) & (up >= 0), tones, np.nan)
    tones = np.where(up == -1, 0.5, np.where((up == -2) & (jagged(sheet, seed + 6)[:width] > -0.3)[None], 1.1, tones))

    return rounded_ends(tones, ends), stone


def rounded_ends(tones, ends):
    """An open end is broken off, not rounded: two slants and a lit or a dark edge down them."""
    for hand, order in (('l', slice(None)), ('r', slice(None, None, -1))):
        if hand in ends:
            turned = tones[:, order]
            for row, count in enumerate((3, 1, 1, 0, 0, 0, 1, 1, 0, 0, 0)):
                turned[WALK + row, :count] = np.nan
                if not np.isnan(turned[WALK + row, count]):
                    turned[WALK + row, count] = (6.6 if hand == 'l' else 1.4) - row * 0.12
                    turned[WALK + row, count + 1] += 0.8 if hand == 'l' else -1

    return tones


def guano(width, seed, where):
    """The pale crust bats leave: over some stretches of a top, thick or thin, run down in drips."""
    crust = line(width, 30, seed) + 0.35 * line(width, 8, seed + 1)
    deep = np.where(crust > where, 1.4 + (crust - where) * 6 + line(width, 3, seed + 2) * 2, 0).round().clip(0, 9).astype(int)
    rows = np.arange(32)[:, None] - WALK
    rise, up = (deep > 3).astype(int) + (deep > 6), deep[None] - 1 - rows
    tone = np.interp(rows, (-2, 0, 1, 3, 7), (7.6, 7.2, 6.2, 5.4, 4.6)) - (up == 0) * 1.1
    tone += noise((max(width, 32), 32), (3, 6), seed + 3)[:, :width] * 0.7

    return np.where((rows >= -rise[None]) & (up >= 0) & (deep[None] > 0), tone, np.nan)


def side(which, rows, seed):
    """A side sixteen wide: the ends of beds, one out, the next in, clear past what the rim covers."""
    random, height = np.random.default_rng(seed), sum(rows)
    sheet = max(height, 64)
    tones = chips((64, sheet), (27, 21), seed, FLANK)[0][:height, 20:20 + CELL].copy()
    back = np.concatenate([np.full(tall, random.choice((0, 0, 1, 1, 2, 3))) + (np.arange(tall) > tall * 0.6) * random.integers(0, 2) for tall in rows])
    first = np.concatenate([np.arange(tall) for tall in rows])
    out = np.concatenate([[1], back[:-1]]) - back
    x = np.arange(CELL)[None] if which == 'l' else CELL - 1 - np.arange(CELL)[None]
    far = x - back[:, None]

    light = ((0, 1, 2, 4), (1.5, 0.8, 0.3, 0)) if which == 'l' else ((0, 1, 2, 4, 7), (-2.6, -1.9, -1.2, -0.7, -0.3))
    tones += np.interp(far, *light)
    proud = np.repeat([max(0, int(out[i])) for i in np.flatnonzero(first == 0)], rows)
    tones += ((first == 0) & (proud > 0))[:, None] * (far < proud[:, None] + 2) * 1.2
    tones -= (np.roll(first, -1) == 0)[:, None] * (far < 5) * 1.2
    inward = 5.5 + jagged(sheet, seed + 2, (2, 3, 5, 8), (0.8, 2.5), False)[:height] * 2.2

    return np.where((far >= 0) & (far < inward[:, None]), tones, np.nan)


def foot(width, seed):
    """An underside of split stone, in the dark, its foot a jagged line."""
    sheet = max(width, 64)
    tones = chips((sheet, 32), (14, 10), seed)[0][:CELL, :width].copy()
    down = (13.6 + jagged(sheet, seed + 3)[:width] * 1.6).round().clip(12, 15).astype(int)
    rows = np.arange(CELL)[:, None]
    up = down[None] - rows
    tones -= np.interp(up, (0, 1, 3, 6), (2.8, 2.1, 1.4, 0.7))
    start = 11 + jagged(sheet, seed + 5)[:width] * 1.6

    return np.where((up >= 0) & (rows >= start[None]), tones, np.nan)
