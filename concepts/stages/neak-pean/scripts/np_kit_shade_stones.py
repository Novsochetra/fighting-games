"""Stones of the shaded kits: rounded, worn, no two alike, lit on the upper left and turning into jade
shade on the lower right, as in the paintings `tile-drain-blocks` and `tile-pool-blocks`.

A stone is a box (left, top, wide, tall) on a sheet that wraps round, its last column and row left to
the joint. `field` finds each pixel's stone, how deep in it the pixel lies and which way its edge
faces; `shaded` gives it its tone.
"""
import numpy as np

from np_kit_shade_matter import LIGHT, noise


def rounded(across, down, wide, tall, corner):
    """How deep in a rounded box each pixel is (below 0 outside), and which way its nearest edge faces."""
    half = np.array([(wide - 1) / 2, (tall - 1) / 2])
    corner = min(corner, half.min())
    x, y = across - half[0] - 0.5, down - half[1] - 0.5
    over = np.dstack([np.abs(x) - (half[0] - corner), np.abs(y) - (half[1] - corner)])
    outer = np.maximum(over, 0)
    round_part = np.hypot(outer[..., 0], outer[..., 1])
    deep = corner - round_part - np.minimum(over.max(-1), 0)
    flat = np.dstack([over[..., 0] >= over[..., 1], over[..., 0] < over[..., 1]]).astype(float)
    turned = np.where((round_part > 0)[..., None], outer / np.maximum(round_part, 1e-6)[..., None], flat)
    faces = turned * np.dstack([np.sign(x), np.sign(y)])

    return deep, faces


def field(size, stones, seed, corner=(2, 4.5), warp=1.1, lattice=(9, 7)):
    width, height = size
    random = np.random.default_rng(seed)
    bend = [noise(size, lattice, seed + 61) * warp, noise(size, lattice, seed + 62) * warp]
    deep = np.full((height, width), -9.0)
    stone, faces, place = np.zeros((height, width), int), np.zeros((height, width, 2)), np.zeros((height, width, 2))
    for i, (left, top, wide, tall) in enumerate(stones):
        y, x = np.mgrid[-2:tall + 2, -2:wide + 2]
        into = (y + top) % height, (x + left) % width
        across, down = x + 0.5 + bend[0][into], y + 0.5 + bend[1][into]
        mine, facing = rounded(across, down, wide, tall, random.uniform(*corner))
        nearer = mine > deep[into]
        rows, columns = into[0][nearer], into[1][nearer]
        deep[rows, columns], stone[rows, columns] = mine[nearer], i
        faces[rows, columns] = facing[nearer]
        place[rows, columns] = np.dstack([across / wide * 2 - 1, down / tall * 2 - 1])[nearer]

    return dict(stone=stone, deep=deep, faces=faces, place=place, count=len(stones), random=random, seed=seed)


def shaded(stones, spec):
    """The tones: a broken bright line where an edge faces the light, two steps of shade where it turns
    away, a body with patches of wear; shy stones (`shy`) stand out less, so the eye finds calm places."""
    size = stones['deep'].shape[::-1]
    random, deep = stones['random'], stones['deep']
    own = random.normal(0, spec.get('own', 0.35), stones['count'])[stones['stone']]
    bold = random.uniform(spec.get('shy', 0.5), 1, stones['count'])[stones['stone']]
    wear = noise(size, spec.get('grain', (3, 2)), stones['seed'] + 5)
    body = spec['base'] + own + noise(size, spec.get('patch', (70, 44)), stones['seed'] + 6) * spec.get('broad', 0.45)
    tones = body + wear * spec.get('rough', 0.6) + (stones['place'] @ LIGHT) * spec.get('round', 0.55) * bold

    outer, second = deep < 1.05, (deep >= 1.05) & (deep < 2.1)
    facing = stones['faces'] @ LIGHT
    lit, away = facing > 0.3, facing < -0.2
    bright = spec.get('edge', 2.2) * bold * np.where(wear < -0.35, 0.35, 1)
    dark = spec.get('turn', 1.9) * bold
    tones = tones + np.where(outer & lit, bright, 0) + np.where(second & lit, bright * 0.4, 0)
    tones = tones - np.where(outer & away, dark, 0) - np.where(second & away, dark * 0.5, 0)

    joint = spec['joint'] + noise(size, (26, 18), stones['seed'] + 7) * spec.get('silt', 0.7)

    return np.where(deep <= 0, joint, tones)


def pitted(tones, stones, count, seed):
    """Laterite's small holes: a dark pixel or two, the lower lip of each catching the light."""
    random = np.random.default_rng(seed)
    height, width = tones.shape
    out = tones.copy()
    for x, y in zip(random.integers(0, width, count), random.integers(0, height, count)):
        if stones['deep'][y, x] < 2.6:
            continue

        for column in range(x, x + int(random.integers(1, 4))):
            out[y, column % width] -= 1.6
            out[(y + 1) % height, column % width] += 0.8

    return out


def cracked(tones, stones, share, seed):
    """A crack through some of the stones, in from an edge, light along its right side."""
    random = np.random.default_rng(seed)
    height, width = tones.shape
    out = tones.copy()
    for one in random.permutation(stones['count'])[:int(share * stones['count'])]:
        rows, columns = np.nonzero((stones['stone'] == one) & (stones['deep'] > 0))
        if len(rows) < 90 or np.ptp(columns) > 60 or np.ptp(rows) > 60:
            continue

        x, y = int(random.choice(columns)), rows.min()
        lean = random.choice((-1, 1))
        for _ in range(int(random.integers(5, 13))):
            if not (stones['stone'][y % height, x % width] == one and stones['deep'][y % height, x % width] > 0):
                break

            out[y, x] -= 2
            out[y, (x + 1) % width] += 0.6
            x = (x + int(random.choice((0, lean, lean, 0)))) % width
            y = (y + int(random.random() < 0.8)) % height

    return out
