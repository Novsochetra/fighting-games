"""The low fields at the foot of the dikes: banks of clay hardly out of the water with young rice on
them, and rice standing in the water in rows."""
import numpy as np

from pd_kit_fields import CLAY, GRASS
from pd_kit_matter import calmed, cells, noise, paint, ramp, shaded
from pd_zone_canal_life import ducklings
from pd_zone_fields_shore import in_sight, lilies, softened, stake_rings, stakes
from pd_zone_fields_tools import blank, picture

RICE = ramp('#26351b', '#3d5524', '#5b7a2e', '#7fa03a', '#a3bf4c', '#c6d768', '#e6ea96')
PEWTER = (196, 200, 188)
SPEC = dict(base=2.6, joint=0.5, joint_tone=1.2, round=0.6, own=0.2, rough=0.5, broad=0.4, edge=0.4, faint=0.1)


def clump(tones, spot, tall, bend, seed):
    """One hill of young rice: thin blades out of one root, bent `bend` more to the right."""
    random = np.random.default_rng(seed)
    count = int(random.integers(5, 8))
    for i in range(count):
        side = (i / (count - 1) - 0.5) * 2
        high = int(round(tall * random.uniform(0.7, 1) * (1 - 0.3 * abs(side))))
        lean = side * 0.75 + random.uniform(-0.15, 0.15)
        light = 5.4 if i % 2 else 3.4
        for step in range(high):
            share = step / max(1, high - 1)
            x = round(spot[0] + side * 1.2 + lean * share ** 1.5 * high * 0.5 + bend * share ** 2)
            if 0 <= x < tones.shape[1] and 0 <= spot[1] - step < tones.shape[0]:
                tones[spot[1] - step, x] = 1.2 + (light - 1.2) * share

    return tones


def planted(size, spots, bend):
    tones = np.full((size[1], size[0]), np.nan)
    for seed, (x, foot, tall) in enumerate(spots):
        clump(tones, (x, foot), tall, bend, seed + x)

    return paint(tones, RICE)


def bank(width, seed, hump):
    """The clay of a low bank: a long flat back, both ends running down into the water."""
    random = np.random.default_rng(seed)
    x = np.arange(width)
    ends = np.minimum(x, width - 1 - x)
    top = 14 - np.minimum(ends * 0.55, hump) - noise((max(width, 16), 8), (13, 8), seed)[0][:width] * 1.2
    top = top.round().astype(int)
    grass = np.full((24, width), np.nan)
    for column in range(1, width - 1):
        long = random.choice((2, 3, 3, 4, 5))
        for step in range(-1, long):
            if 0 <= top[column] + step < 24:
                grass[top[column] + step, column] = 4.6 - step * 0.9 + random.normal(0, 0.4)

    green = paint(grass, GRASS)

    rows = np.arange(24)[:, None]
    field = shaded(cells((width, 32), (9, 6), seed, sizes=0.4, warp=2), SPEC)
    tones = np.where((rows >= top[None]) & (rows < 20), field[:24] - (rows - top[None]) * 0.05, np.nan)
    clay = paint(calmed(tones), CLAY)

    return np.where(green[..., 3:] > 0, green, clay), top


def low_field(width, seed, tall=(8, 12), hump=6):
    """A strip of the drowned paddy: its foot row 20 goes under the water, its rice sways."""
    random = np.random.default_rng(seed)
    ground, top = bank(width, seed, hump)
    spots, x = [], 6
    while x < width - 5:
        spots.append((int(x), int(top[int(x)]) + 14, int(random.integers(*tall))))
        x += random.choice((5, 6, 6, 7, 9))

    frames = []
    for bend in (0, 1.4, 2.8):
        out = blank(width, 36)
        out[14:] = ground[:22]
        rice = planted((width, 36), spots, bend)
        frames.append(picture(np.where(rice[..., 3:] > 0, rice, out)[:34]))

    return frames


def sprig(tones, spot, kind, bend, seed):
    """One hill of rice in one of three shapes: a full fan, two or three tall blades gone over to the
    right, a late seedling hardly out of the water."""
    if kind == 'fan':
        return clump(tones, spot, int(np.random.default_rng(seed).integers(9, 13)), bend, seed)

    random = np.random.default_rng(seed)
    blades = ((0, 13, 0.5), (1, 10, 0.95), (-1, 8, -0.25)) if kind == 'tall' else ((0, 5, 0.1), (1, 4, 0.8), (-1, 3, -0.7))
    for i, (root, tall, lean) in enumerate(blades[: int(random.integers(2, 4))]):
        long = tall + int(random.integers(-1, 2))
        for step in range(long):
            share = step / max(1, long - 1)
            x = round(spot[0] + root + (lean * long * 0.5 + bend) * share ** 1.8)
            if 0 <= x < tones.shape[1] and 0 <= spot[1] - step < tones.shape[0]:
                tones[spot[1] - step, x] = 1.4 + (4.6 - i * 0.7) * share

    return tones


def seedlings(width, seed, hills):
    """Young rice standing in the near water, `hills` (F a full hill, T a tall thin one, s a late one,
    a dot a gap) from left to right, none in line with the next, the full ones in a thin ring of light."""
    random = np.random.default_rng(seed)
    kinds = {'F': 'fan', 'T': 'tall', 's': 'late'}
    apart = (width - 14) / max(1, len(hills) - 1)
    spots = [(round(7 + i * apart + random.uniform(-3, 3)), 17 + int(random.integers(0, 4)), kinds[hill])
             for i, hill in enumerate(hills) if hill != '.']

    frames = []
    for i, bend in enumerate((0, 1.2, 2.4)):
        out, tones = blank(width, 23), np.full((23, width), np.nan)
        for x, foot, kind in sorted(spots, key=lambda spot: spot[1]):
            reach = {'fan': 4, 'tall': 2, 'late': 1}[kind]
            for column in range(x - reach - (i + x) % 2, x + reach + 1):
                if 0 <= column < width and abs(column - x) > (kind == 'fan') and (column + foot) % 5:
                    out[foot + 1, column] = (*PEWTER, 190)
            sprig(tones, (x, foot), kind, bend, seed + x)
        rice = paint(tones, RICE)
        frames.append(picture(np.where(rice[..., 3:] > 0, rice, out)))

    return frames


# the rows in the near water: how wide, and which hill stands where; no two strips have one rhythm
ROWS = {'long': (112, 21, 'FsT.FF.sT..Fs'), 'short': (62, 22, 'T.Fs.FT'), 'thin': (84, 23, 's.T...Fs..T'),
        'thick': (74, 24, 'FTsFF.TF')}


def water_pieces():
    fields = {'long': low_field(118, 3), 'mid': low_field(76, 9, hump=5), 'short': low_field(44, 14, (7, 10), 4)}
    rows = {name: seedlings(*spec) for name, spec in ROWS.items()}
    out = {}
    for prefix, made in (('fields-bank', fields), ('fields-rows', rows)):
        for name, frames in made.items():
            out.update({f'{prefix}-{name}-{i}': frame for i, frame in enumerate(frames)})

    out.update(in_sight('duck', (1.35, 1.35, 1.3)))
    out.update({f'fields-ducklings-{beat}': ducklings(beat) for beat in range(4)})

    out.update({f'fields-weeds-{beat}': softened(f'float-weeds-{beat}') for beat in range(4)})

    for name, args in (('stakes', (30, 56, 4)), ('props', (14, 56, 7, 12, (24, 28)))):
        out[f'fields-{name}'] = stakes(*args)
        out.update({f'fields-{name}-rings-{beat}': ring for beat, ring in enumerate(stake_rings(*args))})

    return {**out, 'fields-lilies': lilies(58, 6)}
