"""The edge of the towers' terrace: slabs of grey sandstone of every length, their upper left edge gold,
over a band of lotus petals that five hundred rains have worn: whole in one stretch, a row of soft bumps
in the next, broken off in a third."""
import numpy as np

from pb_kit_cave_matter import line, noise

CELL, WALK = 16, 16
SLABS = (13, 17, 21, 26, 34, 43)
PETALS = (7, 8, 8, 9)
# how much of a petal's half width each of its rows has, from its tip down, and its tones left to right
TIP = (0.3, 0.62, 0.86, 1, 1, 0.92)
LEAF = ((-1, -0.7, -0.35, 0, 0.35, 0.7, 1), (6.7, 5.7, 3.2, 5.4, 3.8, 3.1, 1.9))


def steps(width, choices, seed, least):
    """Lengths side by side that fill `width`, each start with its length."""
    random, out, x = np.random.default_rng(seed), [], 0
    while x < width:
        wide = int(random.choice(choices))
        wide = width - x if width - x - wide < least else wide
        out.append((x, wide))
        x += wide

    return out


def slabs(width, seed, ends=''):
    """The slabs' faces, rows 0 to 5 under the walk line: worn down at a joint, some a pixel low."""
    tones, random = np.full((6, width), np.nan), np.random.default_rng(seed)
    for x, wide in steps(width, SLABS, seed, 9) if width > CELL else [(0, width)]:
        own, across = random.normal(0, 0.3), np.arange(wide)
        face = np.interp(np.arange(6), (0, 1, 2, 4, 5), (7.4, 6.0, 5.1, 4.5, 3.3))[:, None] + own + noise((max(wide, 16), 8), (6, 2), seed + x)[:6, :wide] * 0.6
        face += np.interp(across, (0, 1, 2), (1.2, 0.5, 0))[None] - np.interp(across, (wide - 3, wide - 1), (0, 1.1))[None]
        if 'l' not in ends or x:
            face[:, 0] = np.where(np.arange(6) < 1, 4.4, 1.4)
        if random.random() < 0.55 and wide > 16:
            chip = int(random.integers(3, 7))
            side = np.arange(chip) + int(random.choice((1, wide - chip - 1)))
            face[0, side], face[1, side] = 4.4, 6.4
        tones[:, x:x + wide] = face

    return tones


def petals(width, seed):
    """The band of petals, rows 6 to 14: a groove, the leaves, and the plain fillet they stand on."""
    tones, random = np.full((9, width), 1.3), np.random.default_rng(seed)
    wear = np.clip(line(width, 38, seed + 1) * 1.1 + 0.3 * line(width, 9, seed + 2) + 0.28, 0, 1)
    for x, wide in steps(width, PETALS, seed + 3, 6):
        far = (np.arange(wide) + 0.5) / wide * 2 - 1
        own = random.normal(0, 0.25)
        for row, share in enumerate(TIP):
            inside = np.abs(far) <= share
            tones[1 + row, x:x + wide][inside] = np.interp(far[inside] / share, *LEAF) + own - row * 0.12 + (row == 0) * 0.7

    plain = np.interp(np.arange(9), (0, 1, 3, 6), (1.8, 5.4, 4.6, 3.2))[:, None] + noise((max(width, 32), 9), (4, 3), seed + 4)[:, :width] * 0.7
    tones = tones * (1 - wear[None] * 0.85) + plain * wear[None] * 0.85
    fillet = 5.3 + line(width, 7, seed + 5) * 0.6
    tones[7], tones[8] = fillet, fillet - 2.1

    return tones


def broken(tones, seed, share):
    """Where the edge is gone: the band breaks off along a jagged line and the dark behind it shows."""
    width = tones.shape[1]
    gone = line(width, 21, seed) + 0.4 * line(width, 5, seed + 1)
    down = np.where(gone > share, 15 - (gone - share) * 22 + line(width, 3, seed + 2) * 1.6, 99).round()
    rows = np.arange(len(tones))[:, None]
    lip = np.where(rows == down[None] - 1, 2.0, np.where(rows == down[None] - 2, 3.0, tones))

    return np.where(rows >= np.maximum(down, 6)[None], np.nan, lip)


def edge(width, seed, ends=''):
    """The whole edge on 32 rows, the walk line on row 16."""
    tones = np.full((32, width), np.nan)
    tones[WALK:WALK + 6] = slabs(width, seed, ends)
    tones[WALK + 6:WALK + 15] = petals(width, seed + 10)
    tones[WALK:] = tones[WALK:] if ends else broken(tones[WALK:], seed + 20, 0.62)

    for hand, order in (('l', slice(None)), ('r', slice(None, None, -1))):
        if hand in ends:
            turned = tones[:, order]
            for row, count in enumerate((2, 1, 0, 0, 0, 1, 2, 2, 1, 1, 0, 0, 1, 2, 2)):
                turned[WALK + row, :count] = np.nan
                turned[WALK + row, count] = 6.9 - row * 0.14 if hand == 'l' else 1.6

    return tones


def quoins(which, rows, seed):
    """A side sixteen wide: the ends of the courses, one long and one short, clear past what the rim
    covers. Gold down the left, the shade of the evening down the right."""
    random, tones, top = np.random.default_rng(seed), np.full((sum(rows), CELL), np.nan), 0
    kinds = np.zeros(tones.shape, int)
    lit = (6.6, 5.3, 4.3, 3.9, 3.7) if which == 'l' else (1.2, 1.9, 2.5, 3.0, 3.3)
    for number, tall in enumerate(rows):
        back, long = int(random.choice((0, 0, 1, 1, 2))), int(random.integers(12, 15) if number % 2 else random.integers(8, 10))
        own, sand = random.normal(0, 0.35), int(random.random() < 0.3)
        for row in range(tall):
            corner = max(0, 2 - row, 2 - (tall - 1 - row)) - (tall < 7)
            first = back + max(0, corner) + int(random.random() < 0.12)
            far = np.arange(max(1, long - first))
            tone = np.interp(far, (0, 1, 2, 4, 7), lit) + own + (1.0 if row == 0 else 0.4 if row == 1 else 0) + random.normal(0, 0.25, len(far))
            tone -= 1.0 if row == tall - 2 else 0
            tone = np.full(len(far), 1.0) if row == tall - 1 else np.where(far == len(far) - 1, 1.3, tone)
            at = first + far if which == 'l' else CELL - 1 - first - far
            tones[top + row, at], kinds[top + row] = tone, sand
        top += tall

    return tones, kinds


def undersides(width, seed):
    """The feet of the lowest stones, in the shade: each broken off at a height of its own."""
    random, tones = np.random.default_rng(seed), np.full((CELL, width), np.nan)
    for x, wide in steps(width, (5, 8, 11, 15), seed, 4):
        foot, slant = random.uniform(12, 15.4), random.uniform(-1.5, 1.5)
        for i in range(wide):
            down = int(np.clip(foot + slant * (i / wide - 0.5) - (i in (0, wide - 1)), 11, 15))
            rows = np.arange(int(random.integers(9, 12)), down + 1)
            tones[rows, x + i] = np.interp(down - rows, (0, 1, 3, 6), (0.7, 1.3, 2.1, 2.9)) + (0.8 if i == 0 else -0.7 if i == wide - 1 else 0)

    return tones
