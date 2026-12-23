"""What is left when a thing breaks, and what lies about: slanted boards and canes, torn edges,
shards, spilt grain, straw, a wet sliver of floor."""
import numpy as np

from bm_kit_matter import LIGHT, noise
from bm_props_matter import blank, drawn, lay, put
from bm_props_shapes import ringed


def beam(out, start, end, thick, ink, seed=1, base=0.56, streak=0.12):
    """A board or a cane laid from `start` to `end`, square at both ends, its grain along it."""
    start, end = np.asarray(start, float), np.asarray(end, float)
    long = np.hypot(*(end - start))
    along = (end - start) / long
    side = np.array([-along[1], along[0]])
    side = side if side @ LIGHT > 0 else -side
    y, x = np.mgrid[0:out.height, 0:out.width]
    length = (x - start[0]) * along[0] + (y - start[1]) * along[1]
    across = (x - start[0]) * side[0] + (y - start[1]) * side[1]
    inside = (length >= -0.5) & (length <= long + 0.5) & (np.abs(across) <= thick / 2)
    lines = noise((64, 16), (13, 1.7), seed)[np.clip(across + 8, 0, 15).astype(int), np.clip(length, 0, 63).astype(int)]
    light = base + across / thick * 0.62 + lines * streak

    return put(out, ringed(np.where(inside, np.clip(light, 0.16, 1), np.nan)), ink)


def cord(out, start, end, ink='rope', light=0.72):
    """A thin line drawn tight from one point to another."""
    (left, top), (right, foot) = start, end
    steps = max(abs(right - left), abs(foot - top), 1)
    for step in range(round(steps) + 1):
        x, y = round(left + (right - left) * step / steps), round(top + (foot - top) * step / steps)
        if 0 <= x < out.width and 0 <= y < out.height:
            out.light[y, x], out.ink[y, x] = light - 0.26 * (step % 3 == 2), ink

    return out


def torn(drawing, row, seed, rough=4, every=2.6):
    """All of a thing above about `row` gone, the edge it leaves jagged and lit."""
    line = noise((max(drawing.width, 16), 16), (every, 16), seed)[0] * rough + row
    for x in range(drawing.width):
        edge = int(round(line[x]))
        solid = np.flatnonzero(~np.isnan(drawing.light[:, x]))
        drawing.light[:max(0, edge), x], drawing.ink[:max(0, edge), x] = np.nan, ''
        if len(solid) and 0 <= edge < drawing.height - 1 and drawing.light[edge, x] > 0:
            drawing.light[edge, x] = 0.0
            drawing.light[edge + 1, x] = max(drawing.light[edge + 1, x], 0.84)

    return drawing


def splintered(out, tip, toward, seed, count=5):
    """Pale raw wood where a beam snapped at `tip`, its spikes pointing `toward` the gap."""
    random = np.random.default_rng(seed)
    along = np.asarray(toward, float) / np.hypot(*toward)
    for i in range(count):
        root = np.asarray(tip, float) + np.array([-along[1], along[0]]) * (i - (count - 1) / 2)
        for step in range(-1, int(random.integers(1, 5))):
            x, y = (root + along * step).round().astype(int)
            if 0 <= y < out.height and 0 <= x < out.width:
                out.light[y, x], out.ink[y, x] = 0.96 - 0.1 * step, 'straw'

    return out


SHARDS = (
    ('..kk...', '.khhk..', 'khhmmk.', 'kmmmddk', '.kkkkk.'),
    ('kkk....', 'khhkk..', 'khmmmk.', '.kmddk.', '..kkk..'),
    ('...kk', '.kkhk', 'khhmk', 'kmddk', '.kkk.'),
    ('.kk.', 'khmk', 'kmdk', '.kk.'),
    ('..kkk..', '.khhmk.', 'khmkkdk', 'kmk..kk'),
)


def shard(kind, ink='clay'):
    return drawn(SHARDS[kind], dict(k=(ink, 0.0), h=(ink, 0.86), m=(ink, 0.58), d=(ink, 0.34)))


def shards(out, places, foot, inks=('clay',)):
    """(kind, x) along the row `foot`, the inks in turn."""
    for i, (kind, x) in enumerate(places):
        piece = shard(kind, inks[i % len(inks)])
        lay(out, piece, x, foot + 1 - piece.height)

    return out


def heap(width, height, seed, ink, base=0.62, rough=0.5, lean=0.0):
    """Loose stuff where it ran out: a low mound of grains."""
    random = np.random.default_rng(seed)
    x = (np.arange(width) + 0.5) / width * 2 - 1
    top = height * np.abs(x - lean * (1 - x * x)) ** 1.5 + random.uniform(0, rough, width)
    y, across = np.mgrid[0:height, 0:width]
    inside = y >= top[None]
    light = base - across / width * 0.24 - y / height * 0.16 + random.choice((-0.14, 0, 0, 0.16), (height, width))

    return put(blank(width, height), ringed(np.where(inside, np.clip(light, 0.18, 1), np.nan)), ink)


def straw(out, spot, width, seed, ink='straw', tall=4):
    """Packing straw that sticks out over an edge, stalk by stalk."""
    random = np.random.default_rng(seed)
    left, foot = spot
    for x in range(left, left + width):
        long = int(random.integers(1, tall + 1))
        lean = random.uniform(-0.6, 0.6)
        light = random.choice((0.4, 0.6, 0.8, 0.95))
        for step in range(long):
            column = round(x + lean * step)
            if 0 <= column < out.width and 0 <= foot - step < out.height:
                out.light[foot - step, column], out.ink[foot - step, column] = light, ink

    return out


def wet(width, seed, ink='water_moat', rows=2):
    """A film of water seen from the side: a bright broken line, a darker one under it."""
    random = np.random.default_rng(seed)
    out = blank(width, rows)
    out.ink[:] = ink
    out.light[0] = np.where(noise((max(width, 16), 16), (4, 16), seed)[0][:width] > -0.1, 0.86, 0.6)
    out.light[1:] = 0.38
    for row in range(rows):
        inset = int(random.integers(1, 3)) + row * 2
        for part in (slice(0, inset if row else 0), slice(width - inset if row else width, width)):
            out.light[row, part], out.ink[row, part] = np.nan, ''

    return out
