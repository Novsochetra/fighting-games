"""Cut mouldings: bands of slab, fillet, half round and lotus petals, each petal carved with a double
rim by another hand, so never two the same; worn, chipped and split stone by stone. Tones only."""
import numpy as np

from bc_kit_rims import filled

CELL = 16
DEEP = 1.1


def outline(tall, spread, full):
    """Half a petal's width row by row, from where it hangs down to its point."""
    down = np.maximum(0, (np.arange(tall) + 0.5) / tall - full) / (1 - full)

    return spread * (1 - down ** 1.9) ** 0.72


def petal(tall, body, make):
    """One petal hanging down, a block wide: a lit rim, a groove, a raised middle; the ground behind is
    dark. `make` says how wide it is, where it starts to turn, and what its middle carries."""
    out = np.full((tall, CELL), np.nan)
    half = outline(tall, make['spread'], make['full'])
    across = np.arange(CELL) - (CELL - 1) / 2
    for row in range(tall):
        rim = half[row] - np.abs(across)
        next_rim = (half[row + 1] if row + 1 < tall else -1) - np.abs(across)
        solid = rim > -0.5
        edge = solid & ((rim < 0.5) | (next_rim <= -0.5))
        groove = solid & ~edge & ((rim < 1.5) | (next_rim <= 0.5))
        lie = row / tall
        tones = np.where(across < 0, body + 0.9 - lie, body - 0.1 - lie * 1.3)
        tones = np.where(groove, body - 2.5, tones)
        tones = np.where(edge, np.where(across < 0, body + 1.7, body + 0.5), tones)
        out[row, solid] = tones[solid]

    return carved(out, body, make)


def carved(out, body, make):
    """What a petal's middle carries: nothing, a rib down it, a bud, or a break."""
    tall, middle = len(out), CELL // 2
    if make['holds'] == 'rib':
        out[1:tall - 4, middle] = body - 1.7
        out[1:tall - 4, middle - 1] += 0.6
    if make['holds'] == 'bud':
        out[2:5, middle - 1:middle + 1] = body + 1.4
        out[2:5, middle + 1] = out[5, middle - 1:middle + 1] = body - 1.9
    if make['holds'] == 'break':
        rows = np.arange(tall)[:, None] + (np.arange(CELL)[None] - middle) * make['slant']
        gone = (rows > tall * 0.55) & ~np.isnan(out)
        out[gone] = body - 1.7 - (rows[gone] < tall * 0.55 + 1) * 1.4

    return out


def petals(width, tall, spec, seed, up=False):
    """A band of petals, one to a block so that every corner ends on a whole one, each cut by another
    hand; in the gaps between them the tips of the row behind."""
    random = np.random.default_rng(seed)
    y, x = np.mgrid[0:tall, 0:width]
    beside = np.minimum(x % CELL, CELL - 1 - x % CELL)
    out = np.where((y >= tall - 3) & (beside < y - tall + 3), DEEP + 2.4 - (x % CELL == 0), DEEP)
    out[tall - 1] = DEEP
    for left in range(0, width, CELL):
        make = dict(spread=random.uniform(6.6, 7.6), full=random.uniform(0.14, 0.3), slant=random.uniform(-0.5, 0.5),
                    holds=str(random.choice(['plain', 'rib', 'bud', 'break'], p=spec['holds'])))
        made = petal(tall, spec['body'] + random.normal(0, spec['own']), make)
        out[:, left:left + CELL] = np.where(np.isnan(made), out[:, left:left + CELL], made)

    return raised(out, spec) if up else out


def raised(out, spec):
    """The same petals standing up: turned over, their tips now the part that takes the light."""
    turned = out[::-1].copy()
    solid = turned > DEEP + 3
    tip = solid & ~np.roll(solid, 1, 0)
    tip[0] = solid[0]
    turned[tip] = spec['body'] + 1.9

    return turned


def stones(width, wides, spec, random):
    """How far each column's stone differs in tone, and where the joints between them stand."""
    own, joint = np.zeros(width), np.zeros(width, bool)
    x = 0
    for wide in filled(width, wides, random):
        own[x:x + wide] = random.normal(0, spec['own'])
        joint[x] = True
        x += wide

    return own, joint


def slab(width, tones, wides, spec, seed):
    """A level band, one tone a row, cut into stones; its joints are fine, some of its edges chipped."""
    random = np.random.default_rng(seed)
    own, joint = stones(width, wides, spec, random)
    tones = np.asarray(tones, float)[:, None]
    out = tones + own[None] * (tones > 2.4)
    out[:, joint] = np.minimum(out[:, joint], 2.2)
    out[:, np.roll(joint, 1)] += 0.8 * (tones > 2.4)
    for _ in range(round(width / 64 * spec.get('chips', 1))):
        x, wide = int(random.integers(0, width)), int(random.integers(2, 6))
        columns = np.arange(x, x + wide) % width
        out[0, columns] = np.minimum(out[0, columns], 3.4)
        out[min(1, len(out) - 1), columns[1:]] += 0.7

    return out


def round_tones(tall, top, foot):
    """A half round: lit just over its middle, dark as it turns under."""
    down = (np.arange(tall) + 0.5) / tall
    lit = np.cos((down - 0.26) * np.pi * 0.95)

    return foot + (top - foot) * np.clip(lit, 0, 1)


def split(tones, count, long, seed):
    """Hairline cracks down through whatever bands they meet."""
    random = np.random.default_rng(seed)
    height, width = tones.shape
    out = tones.copy()
    for _ in range(count):
        x, top = float(random.integers(0, width)), int(random.integers(0, height))
        for step in range(int(random.integers(*long))):
            y, column = (top + step) % height, round(x) % width
            if out[y, column] > 2.6:
                out[y, column] = 2
                out[y, (column + 1) % width] += 0.6
            x += random.choice((-1, 0, 0, 1))

    return out
