"""The mantle of wet flowstone over every top of the Shrine Cave: a lit edge the eye finds at once, folds
of every length running down from it into the wall, a dark line under them, and small rimstone pools,
nubs and pearls along it."""
import numpy as np

from pb_kit_cave_matter import line, noise

WALK = 16
HALVES = (2, 2.5, 3, 3.5, 4.5, 6)


def curtain(width, seed):
    """Drapes side by side, each drawn down to a point: 1 at the tip of the longest, 0 where two meet."""
    random = np.random.default_rng(seed)
    out, x, start = np.zeros(width), 0, int(random.integers(0, width))
    while x < width:
        wide = int(2 * random.choice(HALVES))
        wide = width - x if width - x - wide < 4 else wide
        far = np.abs((np.arange(wide) + 0.5) / wide * 2 - 1)
        out[(start + x + np.arange(wide)) % width] = (1 - far ** 1.5) * random.choice((0.2, 0.35, 0.5, 0.75, 1))
        x += wide

    return out


def hang(width, seed, low, more):
    """How far the mantle runs down in each column: drapes of every width and length, long where the
    water ran and short between."""
    long = np.clip(0.62 + 0.7 * line(width, 40, seed + 1) + 0.45 * line(width, 13, seed + 3), 0.08, 1.2)

    return low + curtain(width, seed) * more * long + line(width, 24, seed + 2) * 1.2 * (width > 16)


def turned(down, ends):
    """At an open end the mantle runs on down over the corner."""
    out = down.copy()
    for hand, order in (('l', slice(None)), ('r', slice(None, None, -1))):
        if hand in ends:
            out[order][:7] = np.maximum(out[order][:7], (14, 15, 13, 12, 10, 8, 7))

    return out


def starts(width, ends):
    """The row each column's stone starts on: the walk line, rounded off at an open end."""
    top = np.full(width, WALK)
    for hand, order in (('l', slice(None)), ('r', slice(None, None, -1))):
        if hand in ends:
            top[order][:4] = WALK + np.array((3, 2, 1, 1))

    return top


def skin(down, seed, ends=''):
    """The mantle's tones on 32 rows, the walk line on row 16, and the dark line under it, which is
    deep under a thick fold and nearly lost under a thin one."""
    width = len(down)
    top, foot = starts(width, ends), WALK + down.round().astype(int)
    rows = np.arange(32)[:, None]
    deep, up = rows - top[None], foot[None] - 1 - rows

    lean = np.clip((np.roll(down, -1) - np.roll(down, 1)) * 0.4, -1.5, 1.4) * (0.4 if ends else 1)
    flutes = noise((max(width, 32), 64), (2.4, 40), seed + 7)[:32, :width] * 0.9 + line(width, 26, seed + 8)[None] * 0.6
    tones = np.interp(deep, (0, 1, 2, 3, 5, 9, 15), (7.6, 6.7, 6.0, 5.5, 5.0, 4.4, 3.9)) + (lean[None] + flutes) * np.clip(deep / 3, 0, 1)
    tones += np.where(up == 0, -0.3, 0) * (deep > 3)
    if 'r' in ends:
        tones[:, -4:] -= np.array((0.6, 1.5, 2.6, 3.6))[None] * (deep[:, -4:] > 0)

    tones = np.where((deep >= 0) & (up >= 0), tones, np.nan)
    cut = np.interp(down, (3, 6, 10), (2.6, 1.3, 0.7)) + line(width, 9, seed + 9) * 0.7

    return np.where(up == -1, cut[None], np.where((up == -2) & (cut[None] < 1.6), cut[None] + 0.8, tones))


def crown(tones, seed):
    """The mantle is not ruled: low swells a pixel over the walk line, two at their middle."""
    width = tones.shape[1]
    rise = (line(width, 9, seed) * 1.3 + line(width, 40, seed + 1) * 1.2 - 0.1).round().clip(0, 2).astype(int)
    for up in (1, 2):
        tones[WALK - up] = np.where(rise >= up, 8 if up == rise.max() else 7.6, tones[WALK - up])
    tones[WALK] = np.where(rise > 0, 6.9, tones[WALK] - (line(width, 6, seed + 2) > 0.35))


def nub(tones, x, tall, half):
    """A small stalagmite: lit on its left, ringed as it grew."""
    width = tones.shape[1]
    for up in range(tall):
        wide = half * (1 - up / tall) ** 0.55 + 0.3
        for far in range(-int(wide), int(wide) + 1):
            tone = 6.7 - far / max(wide, 1) * 1.7 - (up % 3 == 1) * 0.7 + up / tall
            tones[WALK - 1 - up, (x + far) % width] = tone if far < int(wide) else 3.0


def pool(tones, wet, x, wide):
    """A rimstone pool as wide as a step: two low rims with water level between them."""
    width = tones.shape[1]
    at = lambda far: (x + far) % width
    for edge in (0, wide):
        tones[WALK - 2, at(edge)], tones[WALK - 1, at(edge)] = 8, 7.2
        tones[WALK - 1, at(edge + (1 if edge else -1))] = 6.6
    for far in range(1, wide):
        tones[WALK - 2:WALK, at(far)] = np.nan
        wet[WALK - 1, at(far)] = 1 + (far % 7 in (2, 3))
        wet[WALK, at(far)] = 0
