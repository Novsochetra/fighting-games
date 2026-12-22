"""What hangs under the fields' washed-out dikes, three screens of it with no two neighbours alike: long clods
and blunt slabs, stubs, a torn sod with its grass still on it, a curtain of rice roots, and here and
there nothing. Its first five rows lie over the underside's own foot."""
import numpy as np

from pd_kit_atlas import lay
from pd_kit_fringe import rimmed, worn
from pd_kit_matter import calmed, cells, noise, paint, shaded

WIDE, TALL, LEAST = 1152, 40, 6
# each kind: how often, half as wide, how long, how blunt, the air left beside it
KINDS = {
    'clod': (0.24, (4, 7), (13, 23), 1.7, (2, 8)),
    'slab': (0.2, (6, 9), (8, 13), 4.5, (1, 6)),
    'stub': (0.17, (2, 4), (7, 11), 2.2, (1, 7)),
    'sod': (0.15, (6, 8), (10, 16), 3.2, (3, 8)),
    'curtain': (0.14, (5, 9), (16, 33), 1, (3, 7)),
    'gap': (0.1, (4, 9), (0, 0), 1, (0, 3)),
}


def hangings(seed):
    """Each piece as [kind, middle, half as wide, how long], along the strip and never two of a kind."""
    random = np.random.default_rng(seed)
    names, chances = list(KINDS), np.array([KINDS[name][0] for name in KINDS])
    out, x, last = [], 3.0, None
    while x < WIDE - 12:
        chance = np.where([name == last for name in names], 0, chances)
        last = str(random.choice(names, p=chance / chance.sum()))
        _, halves, longs, _, air = KINDS[last]
        half, long = random.uniform(*halves), random.uniform(*longs)
        out.append((last, x + half, half, long))
        x += half * 2 + random.uniform(*air)

    return out


def reach_of(pieces, seed):
    """How far down the clay comes in each column."""
    x = np.arange(WIDE)
    reach = LEAST + noise((WIDE, 16), (7, 16), seed)[0] * 1.6
    for kind, middle, half, long in pieces:
        if kind in ('curtain', 'gap'):
            continue
        share = np.abs(x - middle - 0.8) / half
        reach = np.maximum(reach, long * (1 - np.minimum(share, 1) ** KINDS[kind][3]))

    return reach


def wet_edge(tones, reach, seed):
    """The water still on the clay: a pale line down the lit side of a clod and along its foot, broken."""
    solid = ~np.isnan(tones)
    left = solid & ~np.roll(solid, 1, 1)
    rows = np.arange(len(tones))[:, None]
    low = rows > np.maximum(LEAST + 2, reach[None] * 0.4)
    holds = noise((WIDE, 48), (3, 4), seed)[:len(tones)]
    tones[left & low & (holds > -0.25)] = 4.6
    tones[np.roll(left & low & (holds > 0.1), 1, 1) & solid] = 3.7

    return tones


def clay(seed, spec):
    pieces = hangings(seed)
    field = cells((WIDE, 64), spec['stone'], seed + 1, 0.38, 0.3, spec['warp'])
    tones, stone = shaded(field, spec)[8:8 + TALL], field['stone'][8:8 + TALL]
    reach = reach_of(pieces, seed + 2)
    kept = worn(stone, reach, seed + 3)
    depth = np.arange(TALL)[:, None] / np.maximum(reach, 10)[None]
    body = np.where(kept, tones - depth * spec['fall'] - spec['shade'], np.nan)

    return pieces, reach, wet_edge(rimmed(calmed(body), spec), reach, seed + 4)


def curtains(pieces, seed, count=(5, 9)):
    """Rice roots let down where the clay fell from round them: fine, close, of every length, a few run
    together at the tip."""
    random = np.random.default_rng(seed)
    out = np.full((TALL, WIDE), np.nan)
    for kind, middle, half, long in pieces:
        if kind not in ('curtain', 'clod', 'slab'):
            continue
        many = int(random.integers(*count)) if kind == 'curtain' else int(random.integers(0, 3))
        for _ in range(many):
            x = middle + random.uniform(-half, half)
            foot = long * random.uniform(0.45, 1) if kind == 'curtain' else long + random.uniform(-2, 7)
            drawn = (middle - x) * 0.035 if kind == 'curtain' else random.uniform(-0.12, 0.12)
            start = 1 if kind == 'curtain' else int(long * 0.55)
            tone = random.choice((1.2, 2.0, 2.8, 3.3))
            for y in range(start, int(min(foot, TALL))):
                x += drawn + random.choice((-0.35, 0, 0, 0.35))
                out[y, round(x) % WIDE] = tone - 1.2 * (y - start) / max(1, foot - start)

    return out


def sods(pieces, reach, seed):
    """The turf still on a clod that tore loose: a tuft over its shoulder, a few blades let down."""
    random = np.random.default_rng(seed)
    out = np.full((TALL, WIDE), np.nan)
    for kind, middle, half, long in pieces:
        if kind != 'sod':
            continue
        side = random.choice((-1, 1))
        for x in range(round(middle - half), round(middle + half) + 1):
            crown = long * 0.42 + 1.4 * np.sin(x * 0.9) + side * (x - middle) * 0.22
            for y in range(int(crown), int(crown) + int(random.integers(2, 7))):
                if 5 <= y < TALL and y < reach[x % WIDE] + 4:
                    out[y, x % WIDE] = 4.6 - (y - crown) * 0.75 + random.uniform(-0.5, 0.5)

    return out


def clay_fringe(ramps, spec, seed):
    pieces, reach, tones = clay(seed, spec)
    roots = paint(curtains(pieces, seed + 7), ramps['root'])

    return lay(lay(roots, paint(tones, ramps['clay'])), paint(sods(pieces, reach, seed + 9), ramps['grass']))
