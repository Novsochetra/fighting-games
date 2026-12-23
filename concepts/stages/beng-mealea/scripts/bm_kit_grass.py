"""What grows on a kit's tops: a mat of blades that stands over the walk line and hangs in locks over
the edge, and the loose tufts of a stone top. A top is 32 rows: 16 above the walk line (the atlas's
lip) and 16 under it (its top), and wraps round at its width so its four cells run on."""
import numpy as np

from bm_kit_matter import noise, paint

WALK = 16


def locks(width, spec, random, wrap=True):
    """How many rows of grass hang under the walk line in each column: pointed locks, never a line."""
    long = np.full(width, float(spec['least']))
    x = random.uniform(0, 3)
    while x < width:
        reach = random.choice(spec['locks'])
        slope = random.uniform(1.0, 2.2)
        far = np.abs(np.arange(width) - x)
        far = np.minimum(far, width - far) if wrap else far
        long = np.maximum(long, reach - far * slope)
        x += random.uniform(*spec['apart'])

    return long.round().astype(int)


def drooped(crown, long, ends):
    """At an open end (`l`, `r`) the mat rounds over the corner and hangs longer down the side."""
    for hand, order in (('l', slice(None)), ('r', slice(None, None, -1))):
        if hand in ends:
            crown[order][:3] = np.minimum(crown[order][:3], (-2, -1, 0))
            long[order][:5] += np.array((5, 5, 3, 2, 1))

    return crown, long


def mat(width, spec, seed, ends=''):
    """The mat's tones: light where the blades bend over, dark at the tips of the locks."""
    random = np.random.default_rng(seed)
    out = np.full((32, width), np.nan)
    long = locks(width, spec, random, not ends)
    streak = random.normal(0, 0.55, width)
    streak = (streak + 0.4 * np.roll(streak, 1)) * spec.get('streak', 1)
    crown = (noise((max(width, 16), 8), (5, 8), seed + 1)[0][:width] * 1.2 + 0.4).round().astype(int)
    crown, long = drooped(np.maximum(crown, 0), long, ends)

    for x in range(width):
        top = WALK - crown[x]
        for y in range(top, WALK + long[x]):
            down = (y - top) / max(1, WALK + long[x] - top)
            out[y, x] = spec['light'] - down * spec['fall'] + streak[(x + (y - WALK) // 3) % width]

        out[WALK + long[x] - 1, x] = min(out[WALK + long[x] - 1, x], 1.0)

    return out


def blade(out, spot, tall, lean, tones, wrap=True):
    """One blade, a pixel wide, bending more the higher it goes."""
    x, y = spot
    width = out.shape[1]
    for step in range(tall):
        column = round(x + lean * (step / max(1, tall - 1)) ** 1.6 * tall * 0.5)
        if not wrap and not 0 <= column < width:
            return

        share = step / max(1, tall - 1)
        out[y - step, column % width] = tones[0] + (tones[1] - tones[0]) * share


def tuft(out, spot, spec, random, wrap=True):
    """Blades fanned from one root, the outer ones lower and bent the most, the dark ones behind."""
    count = random.integers(*spec['blades'])
    for i in range(count):
        side = (i / max(1, count - 1) - 0.5) * 2
        tall = int(round(random.uniform(*spec['tall']) * (1 - 0.45 * abs(side))))
        back = i % 2 == 0
        tones = (1.2, 2.6) if back else (2.4, spec['tip'] + random.uniform(-0.6, 0.6))
        root = (spot[0] + side * spec['spread'] + random.uniform(-0.4, 0.4), spot[1])
        blade(out, root, max(2, tall), side + random.uniform(-0.25, 0.25), tones, wrap)


def tufts(out, spec, seed, wrap=True, spots=None):
    random = np.random.default_rng(seed)
    if spots is None:
        spots, x = [], random.uniform(0, spec['every'][0])
        while x < out.shape[1] - (0 if wrap else 2):
            spots.append(x)
            x += random.uniform(*spec['every'])

    for x in spots:
        tuft(out, (x, WALK - 1 + spec.get('root', 0)), spec, random, wrap)

    return out


def shadow_under(picture, colour, alphas=(120, 60)):
    """The soft dark a mat or a slab throws on the wall under it."""
    out = picture.copy()
    solid = picture[..., 3] == 255
    for step, alpha in enumerate(alphas, 1):
        cast = np.zeros_like(solid)
        cast[WALK + step:] = solid[WALK:-step]
        fresh = cast & (out[..., 3] == 0)
        out[fresh] = (*colour, alpha)

    return out


def grown(width, spec, colours, seed, ends=''):
    """A whole grass top as a picture: the mat, then its tufts in front."""
    out = mat(width, spec['mat'], seed, ends)
    for i, kind in enumerate(spec['tufts']):
        tufts(out, kind, seed + 11 * (i + 1), not ends)

    return paint(out, colours)
