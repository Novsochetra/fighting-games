"""The bed of a dry lake cut open from the side: a skin of clay split into plates whose edges curl up,
the cracks between them running down as wedges, and the mud under it broken into blocks."""
import numpy as np

from bc_kit_rims import filled
from bc_kit_tones import noise

WALK = 16


# how much thinner a plate is, so many pixels in from its end, where the sun has curled it up
CURL = (4, 3, 2, 1, 1)


def plate(out, left, wide, spec, random):
    """One plate: a thin dish, its face even, its ends curled up off the clay with dark under them."""
    width = out.shape[1]
    thick = int(random.integers(*spec['thick']))
    lift = [int(random.random() < spec['curls']) for _ in range(2)] if wide > 7 else [0, 0]
    own = random.uniform(-0.7, 0.5)
    for step in range(wide):
        x, near = left + step, min(step, wide - 1 - step)
        if not 0 <= x < width:
            continue

        up = lift[step > wide // 2] * (near < 2)
        thin = CURL[near] if near < len(CURL) and wide > 7 else 0
        foot = WALK + max(2, thick - thin)
        out[WALK - up:foot, x] = spec['light'] - 1.1 + own - (step > wide * 0.62) * 0.6
        out[WALK - up, x] = spec['light'] + 1 + own * 0.5
        out[foot - 1, x] = spec['light'] - 2.6 + own
        out[foot:WALK + thick + 1, x] = 1.1 if thin > 1 else 2.4


def crack(out, x, long, random):
    """A wedge of dark from the skin down, two wide at its mouth, wandering, its right wall lit."""
    height, width = out.shape
    place = float(x)
    for step in range(long):
        y, column = WALK + step, round(place) % width
        if y >= height:
            return

        out[y, column] = 0.6 + step / long * 1.4
        if step < long * 0.4:
            out[y, (column - 1) % width] = 1.2
        if step > 1 and column + 1 < width:
            out[y, column + 1] = 6.2 - step / long * 2
        place += random.choice((-1, 0, 0, 0, 1)) * (step > 2)


def skin(width, spec, seed, ends=''):
    """A walked top of clay: plates of every width with a crack at each joint, clear under them."""
    random = np.random.default_rng(seed)
    out = np.full((32, width), np.nan)
    x = 0
    for wide in filled(width, spec['wide'], random) if width > 16 else [width]:
        plate(out, x, wide, spec, random)
        if width > 16:
            crack(out, x, int(random.integers(*spec['cracks'])), random)
        x += wide
    bare = np.isnan(out[WALK])
    out[WALK, bare] = 1
    for hand, at in (('l', 0), ('r', width - 1)):
        if hand in ends:
            out[WALK - 1:WALK + 1, at] = np.nan

    return out


def clods(labels, spec, seed):
    """Tones of dried mud: it broke into blocks, whose cracks are open under the sun and close farther
    down; a block here and there a shade off, and the damp old silt darker in slow clouds."""
    size = labels.shape[::-1]
    random = np.random.default_rng(seed)
    own = np.clip(random.normal(0, spec['own'], labels.max() + 1), -1.1, 1.1)[labels]
    cloud = noise(size, (60, 34), seed + 1) * spec['cloud'] + noise(size, (5, 4), seed + 2) * spec['rough']
    out = spec['body'] + own + cloud

    shut = noise(size, (30, 20), seed + 3) + noise(size, (7, 6), seed + 4) * 0.5
    gap = labels == 0
    open_gap = gap & (shut > spec['shut'])
    out = np.where(gap, spec['body'] + cloud - 0.9, out)
    out[open_gap] = 1.9
    # the lower and the right wall of a crack look at the light
    for axis in (0, 1):
        sunny = np.roll(open_gap, 1, axis) & ~gap
        out[sunny] += 0.9

    return out


def shells(size, count, seed):
    """Small spiral snails and halves of mussels left in the silt, as tones: shade, body, light."""
    width, height = size
    random = np.random.default_rng(seed)
    out = np.full((height, width), np.nan)
    kinds = (((None, 2, 1), (2, 1, 0)), ((2, 2, None), (1, 0, 1), (None, 1, 0)))
    for _ in range(count):
        x, y = int(random.integers(0, width)), int(random.integers(0, height - 3))
        for row, tones in enumerate(kinds[int(random.integers(0, 2))]):
            for column, tone in enumerate(tones):
                if tone is not None:
                    out[y + row, (x + column) % width] = tone

    return out
