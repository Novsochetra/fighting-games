"""What hangs thin among the teeth: roots that fork."""
import numpy as np

from bc_kit_hang import foot_of


def root(out, spot, long, spec, random, tone=None, turn=0.0):
    """One root, wandering down, a branch leaving it now and then."""
    height, width = out.shape
    x, y = spot
    tone = spec['tone'] if tone is None else tone
    for step in range(int(long)):
        row = int(y + step)
        if row >= height:
            return

        share = step / max(1, long)
        out[row, round(x) % width] = tone - share * spec['fades']
        if spec.get('thick') and share < 0.45 and tone > spec['tone'] - 0.5:
            out[row, (round(x) + 1) % width] = max(0, tone - 1.4)
        turn = np.clip(turn + random.normal(0, 0.16), -0.75, 0.75)
        x += turn
        if random.random() < spec['forks'] and long - step > 5:
            side = random.choice((-1, 1))
            root(out, (x + side, row + 1), (long - step) * random.uniform(0.35, 0.7), {**spec, 'forks': spec['forks'] * 0.4}, random, tone - 0.7, side * 0.55)


def roots(solid, spec, seed):
    """Roots out of the foot of the teeth, a few of them in clusters, as a tree's do."""
    height, width = solid.shape
    random = np.random.default_rng(seed)
    foot = foot_of(solid)
    out = np.full((height, width), np.nan)
    for i in range(spec['count']):
        middle = (i + random.uniform(0.1, 0.9)) * width / spec['count']
        for _ in range(int(random.integers(*spec['cluster']))):
            x = int(middle + random.normal(0, 2.6)) % width
            start = max(1, foot[x] - int(random.integers(3, 9)))
            root(out, (x, start), random.uniform(*spec['long']), spec, random)

    return out
