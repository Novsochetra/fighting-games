"""The matter of a tile kit: stones, clods, bricks and boards set in a field that wraps round on both
sides, so a kit's wall repeats with no seam, no grid and no stone the eye finds twice.

A field is an array of tones: 0 is the darkest colour of the kit's ramp, 1 the next. Tones are
painted as fractions and only become colours at the end (`paint`), so shade is moving a tone down
the ramp and never a colour from outside the kit's palette.
"""
import numpy as np

LIGHT = np.array([-0.58, -0.81])


def ramp(*colours):
    """Dark to light, from hex."""
    return np.array([[int(colour[i:i + 2], 16) for i in (1, 3, 5)] for colour in colours], float)


def paint(tones, colours):
    """Tones onto their ramp; NaN stays clear."""
    solid = ~np.isnan(tones)
    steps = np.clip(np.nan_to_num(tones).round().astype(int), 0, len(colours) - 1)
    out = np.zeros(tones.shape + (4,), np.uint8)
    out[solid, :3] = colours[steps[solid]]
    out[solid, 3] = 255

    return out


def noise(size, lattice, seed):
    """Smooth noise from -1 to 1 that wraps both ways; `lattice` is how wide and tall a patch is."""
    width, height = size
    across, down = max(2, round(width / lattice[0])), max(2, round(height / lattice[1]))
    dots = np.random.default_rng(seed).uniform(-1, 1, (down, across))
    x, y = np.arange(width) * across / width, np.arange(height) * down / height
    column, row = x.astype(int), y.astype(int)
    ease = lambda part: part * part * (3 - 2 * part)
    right, below = ease(x - column)[None], ease(y - row)[:, None]
    at = lambda dy, dx: dots[np.ix_((row + dy) % down, (column + dx) % across)]
    upper = at(0, 0) * (1 - right) + at(0, 1) * right
    lower = at(1, 0) * (1 - right) + at(1, 1) * right

    return upper * (1 - below) + lower * below


def seeds(size, stone, seed, jitter=0.34):
    """One stone's middle for each place of a loose bond: rows shifted by half, every one jittered."""
    width, height = size
    down, across = max(1, round(height / stone[1])), max(1, round(width / stone[0]))
    down += down % 2
    random = np.random.default_rng(seed)
    row, column = np.mgrid[0:down, 0:across].reshape(2, -1)
    x = (column + 0.5 * (row % 2) + 0.25 + random.uniform(-jitter, jitter, row.size)) * width / across
    y = (row + 0.5 + random.uniform(-jitter, jitter, row.size)) * height / down

    return np.column_stack([x % width, y % height]), random


def cells(size, stone, seed, jitter=0.34, sizes=0.22, warp=0.0):
    """Which stone each pixel belongs to, how far it is from that stone's joints, and where it lies in
    the stone (-1 to 1 each way)."""
    width, height = size
    spots, random = seeds(size, stone, seed, jitter)
    weight = random.uniform(1 - sizes, 1 + sizes, len(spots))
    y, x = np.mgrid[0:height, 0:width].astype(float)
    if warp:
        x, y = x + warp * noise(size, (8, 8), seed + 71), y + warp * noise(size, (8, 8), seed + 72)

    across = (x[..., None] - spots[:, 0] + width / 2) % width - width / 2
    down = (y[..., None] - spots[:, 1] + height / 2) % height - height / 2
    far = np.hypot(across / stone[0], down / stone[1]) * 2 / weight
    order = np.argsort(far, axis=-1)[..., :3]
    first, second, third = np.moveaxis(np.take_along_axis(far, order, -1), -1, 0)
    # the third stone counts too, so the corners where three meet come out round
    gap = 1 / (1 / (second - first + 1e-6) + 0.55 / (third - first + 1e-6))
    mine = order[..., 0]
    pick = lambda field: np.take_along_axis(field, mine[..., None], -1)[..., 0]
    place = np.dstack([pick(across) / stone[0], pick(down) / stone[1]]) * 2 / weight[mine][..., None]

    return dict(stone=mine, gap=gap * min(stone) / 2, place=place, count=len(spots), random=random)


def shaded(field, spec):
    """The stones' tones: lit on the upper left, falling to the lower right, each its own shade and
    each standing out as much as it likes (`faint` is how little the shyest does), so the eye finds
    calm places and never a pattern."""
    size = field['gap'].shape[::-1]
    random = field['random']
    own = random.normal(0, spec.get('own', 0.35), field['count'])[field['stone']]
    bold = random.uniform(spec.get('faint', 1), 1, field['count'])[field['stone']]
    lit = field['place'] @ LIGHT
    rough = noise(size, spec.get('grain', (3, 3)), 5) * spec.get('rough', 0.35)
    body = spec['base'] + own + noise(size, spec.get('patch', (32, 24)), 6) * spec.get('broad', 0.3)
    tones = body + rough + lit * spec.get('round', 1.1) * bold

    near = field['gap'] < spec['joint'] + 1.3
    edge = spec.get('edge', 0.7) * bold
    tones += np.where(near & (lit > 0.28), edge, 0) - np.where(near & (lit < -0.25), edge, 0)
    joint = field['gap'] < spec['joint']

    return np.where(joint, body + (spec['joint_tone'] - body) * bold + rough * 0.6, tones)


def calmed(tones, passes=1):
    """Lone pixels take the tone round them: what is left was meant. An edge against the air stays."""
    out = tones.copy()
    for _ in range(passes):
        steps = out.round()
        around = np.stack([np.roll(steps, shift, axis) for axis in (0, 1) for shift in (1, -1)])
        lone = (around != steps).all(0) & ~np.isnan(around).any(0)
        middle = np.median(around, axis=0)
        out[lone] = middle[lone]

    return out
