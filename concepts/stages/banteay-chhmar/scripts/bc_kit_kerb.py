"""Stone tops: a worn kerb of pale slabs with moss under, between and over them.
A top is 32 rows, the walk line on row 16."""
import numpy as np

from bc_kit_light import cracked, lit
from bc_kit_rims import filled, stone_in
from bc_kit_tones import noise

WALK = 16


def slabs(width, spec, seed, ends=''):
    """A course of worn slabs, no two as long or as deep, their upper edge dented but never open."""
    random = np.random.default_rng(seed)
    labels = np.zeros((32, width + 32), int)
    x = 0
    for number, wide in enumerate(filled(width, spec['wide'], random) if width > 16 else [width], 1):
        tall = int(random.integers(spec['tall'][0], spec['tall'][1] + 1))
        stone_in(labels, (x, WALK - int(random.random() < 0.3), x + wide, WALK + tall), number, spec, random)
        x += wide

    # an end is one picture for every end there is, so it wears no mark of its own
    share = 0 if ends else spec.get('cracks', 0)
    tones = cracked(lit(labels, spec['light'], seed + 1), labels, share, seed + 2)[:, :width]
    labels = labels[:, :width]
    solid = labels > 0
    # a joint shows its dark only between two slabs, down to where the lower of them ends
    foot = np.where(solid.any(0), 31 - np.argmax(solid[::-1], 0), 0)
    foot = np.maximum(foot, np.minimum(np.roll(foot, 1), np.roll(foot, -1)))
    rows = np.arange(32)[:, None]
    out = np.where(solid | ((rows >= WALK) & (rows <= foot[None])), tones, np.nan)
    bare = np.isnan(out[WALK])
    out[WALK, bare] = spec['light']['joint']
    out[foot, np.arange(width)] = np.minimum(out[foot, np.arange(width)], 1)
    for hand, at in (('l', 0), ('r', width - 1)):
        if hand in ends:
            out[[WALK - 1, WALK, foot[at], foot[at] - 1], at] = np.nan

    return out


def beard(top, spec, seed):
    """Moss hanging from the foot of a kerb in locks, and creeping up its joints here and there."""
    random = np.random.default_rng(seed)
    height, width = top.shape
    wide = max(width, 64)
    solid = ~np.isnan(top)
    foot = 31 - np.argmax(solid[::-1], 0)
    thick = noise((wide, 8), (12, 8), seed)[0][:width]
    lock = noise((wide, 8), (2.6, 8), seed + 1)[0][:width]
    out = np.full((height, width), np.nan)
    for x in range(width):
        long = round(spec['long'] * max(0, thick[x] + spec['share']) + lock[x] * 2)
        climb = 1 + int(thick[x] > 0.35) + int(thick[x] > 0.6)
        for y in range(foot[x] - climb + 1, min(height, foot[x] + long + 1)):
            if long > 0:
                share = (y - foot[x] + climb) / (long + climb)
                out[y, x] = spec['tone'] - share * spec['fall'] + random.choice((0, 0, 0.7, -0.5)) - lock[x] * 0.5

    return out


def cushions(width, spots, seed):
    """Low pads of moss that have grown over the walk line: (middle, half width, how high)."""
    random = np.random.default_rng(seed)
    out = np.full((32, width), np.nan)
    for x, half, high in spots:
        for column in range(x - half, x + half + 1):
            side = (column - x) / (half + 0.6)
            up = round(high * (1 - side ** 2) ** 0.5 + random.uniform(-0.4, 0.4))
            down = 1 + int(random.integers(0, 3)) + int(abs(side) < 0.5)
            for y in range(WALK - up, WALK + down):
                out[y, column % width] = 4.6 - (y - WALK + up) * 0.75 - side * 0.7

    return out
