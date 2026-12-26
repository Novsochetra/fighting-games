"""Grass on a kit's tops: a thick soft mat that stands over the walk line and hangs over the edge in
locks, blades and odd tufts out of it, a few tiny flowers. A top is 32 rows, the walk line on row 16."""
import numpy as np

from np_kit_tones import noise

WALK = 16


def lock_line(width, spec, random, wrap):
    """How far the mat hangs under the walk line in each column, and where in its lock a column is."""
    long, across = np.full(width, float(spec['least'])), np.zeros(width)
    x = random.uniform(0, 3)
    while x < width:
        reach, half = random.uniform(*spec['locks']), random.uniform(*spec['half'])
        if random.random() < spec.get('odd', 0.12):
            reach += random.uniform(2, 4)

        lean = random.uniform(-0.3, 0.3) * half
        far = np.arange(width) - x
        far = (far + width / 2) % width - width / 2 if wrap else far
        fold = reach * (1 - np.abs((far - lean) / half) ** 1.5)
        across = np.where(fold > long, far / half, across)
        long = np.maximum(long, fold)
        x += half * random.uniform(0.9, 1.7)

    return long.round().astype(int), across


def mat(width, spec, seed, ends=''):
    """The mat's tones: straw-lit where the blades bend over, deep jade at the tips of the locks."""
    random = np.random.default_rng(seed)
    long, across = lock_line(width, spec, random, not ends)
    wide = max(width, 64)
    crown = (noise((wide, 8), (6, 8), seed + 1)[0][:width] * 1.1 + 1.6).round().astype(int)
    for hand, order in (('l', slice(None)), ('r', slice(None, None, -1))):
        if hand in ends:
            crown[order][:3] = np.minimum(crown[order][:3], (-1, 0, 1))
            long[order][:5] = np.minimum(long[order][:5] + np.array((4, 5, 3, 2, 1)), 14)

    streak = noise((wide, 32), (1.7, 5), seed + 2)[:, :width] * 1.15
    clump = noise((wide, 32), (11, 7), seed + 3)[:, :width] * spec['clump']
    out = np.full((32, width), np.nan)
    for x in range(width):
        top, foot = WALK - crown[x], WALK + min(long[x], 15)
        rows = np.arange(top, foot)
        down = (rows - top) / max(1, foot - top)
        out[rows, x] = spec['light'] - spec['fall'] * down ** 0.75 + streak[rows, x] + clump[rows, x] - across[x] * 0.7
        out[top, x] = max(out[top, x], spec['light'])
        out[foot - 1, x] = min(out[foot - 1, x], 0.7)

    return out


def blade(out, spot, tall, lean, tones, wrap):
    """One blade, a pixel wide, bending more the higher it goes."""
    x, y = spot
    for step in range(tall):
        share = step / max(1, tall - 1)
        column = round(x + lean * share ** 1.6 * tall * 0.55)
        if wrap or 0 <= column < out.shape[1]:
            out[max(0, y - step), column % out.shape[1]] = tones[0] + (tones[1] - tones[0]) * share


def fuzz(out, share, tones, random, wrap):
    """Short blades all along the crest, so it is never a ruled line."""
    for x in np.flatnonzero(random.random(out.shape[1]) < share):
        top = np.flatnonzero(~np.isnan(out[:, x]))[0]
        blade(out, (x, top - 1), int(random.choice((1, 1, 2, 2, 3))), random.uniform(-0.7, 0.7), tones, wrap)


def tuft(out, x, spec, random, wrap):
    """Blades fanned from one root, the outer ones lower and bent the most, the dark ones behind."""
    count = int(random.integers(*spec['blades']))
    for i in range(count):
        side = (i / max(1, count - 1) - 0.5) * 2
        tall = int(round(random.uniform(*spec['tall']) * (1 - 0.4 * abs(side))))
        tones = spec['back'] if i % 2 else spec['front']
        blade(out, (x + side * spec['spread'], WALK), max(3, tall), side + random.uniform(-0.3, 0.3), tones, wrap)


def tufts(out, spec, seed, wrap=True, spots=None):
    random = np.random.default_rng(seed)
    if spots is None:
        spots, x = [], random.uniform(0, spec['every'][1])
        while x < out.shape[1] - 2:
            spots.append(x)
            x += random.uniform(*spec['every'])

    for x in spots:
        tuft(out, x, spec, random, wrap)

    return out


def flowers(width, spots, seed):
    """Tiny heads on thin stems, as tones of their own ramp: stem, shade, petal, light, heart."""
    random = np.random.default_rng(seed)
    out = np.full((32, width), np.nan)
    for x, tall in spots:
        for step in range(tall):
            out[WALK - 1 - step, (x + (step > tall // 2)) % width] = 0

        head, left = WALK - 1 - tall, x + int(random.integers(0, 2))
        out[head, [left % width, (left + 1) % width, (left + 2) % width]] = (3, 4, 2)
        out[head - 1, (left + 1) % width] = 3
        out[head + 1, (left + 1) % width] = 1

    return out


def grown(width, spec, seed, ends=''):
    """A whole grass top: the mat, its fuzz, then its tufts in front."""
    out = mat(width, spec['mat'], seed, ends)
    random = np.random.default_rng(seed + 7)
    fuzz(out, spec['fuzz'], (spec['mat']['light'], spec['mat']['light'] + 0.8), random, not ends)
    for i, kind in enumerate(spec['tufts']):
        tufts(out, kind, seed + 11 * (i + 1), not ends)

    return out


def shadow_under(picture, colour, alphas=(150, 100, 50)):
    """The soft dark a mat or a slab throws on the wall under it."""
    out = picture.copy()
    solid = picture[..., 3] == 255
    for step, alpha in enumerate(alphas, 1):
        cast = np.zeros_like(solid)
        cast[WALK + step:] = solid[WALK:-step]
        fresh = cast & (out[..., 3] == 0)
        out[fresh] = (*colour, alpha)

    return out
