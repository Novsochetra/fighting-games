"""The slabs one walks on, seen from the side: a flat face in one or two tones, worn arrises that take
the light in places, never a round one. The two rows of light along the top belong to the atlas, as the
game keeps the wall two rows under a walk line."""
import numpy as np

from bm_kit_matter import noise

SEAM = 0.3
WALK = 2


def slab(box, spec, field, random):
    """One slab as tones, its low edge on a tilt if it has sunk at one end."""
    left, _, wide, tall = box
    own = float(np.clip(random.normal(0, spec['own']), -0.6, 0.6))
    out = np.repeat(np.interp(np.linspace(0, 1, tall), *spec['face'])[:, None], wide, 1) + own
    rough = field[:tall, np.arange(left, left + wide) % field.shape[1]]
    out += np.select([rough > 0.45, rough < -0.45], [1, -1], 0) * spec['rough']
    out[WALK] += np.where(rough[WALK] > -0.2, 0.8, 0)
    lit = int(tall * random.uniform(0.3, 1))
    out[WALK:lit, 0] += 1.1
    out[-1] -= 0.8
    out[1:, -1] -= 0.9

    return worn(out, random)


def worn(out, random):
    """A low corner gone, or the low edge eaten in the middle, on every other slab."""
    tall, wide = out.shape
    chance = random.random()
    if chance < 0.34:
        hand = slice(None) if random.random() < 0.5 else slice(None, None, -1)
        for row, reach in enumerate(range(int(random.integers(2, 5)), 0, -1)):
            out[tall - 1 - row, hand][:reach] = SEAM
    elif chance < 0.56 and wide > 18:
        first, long = int(random.integers(4, wide - 11)), int(random.integers(4, 8))
        out[-1, first:first + long] = SEAM
        out[-2, first + 1:first + long - 2] -= 1.1

    return out


def cracked(out, random):
    """A slab broken across: the crack leans, and the light catches its right lip."""
    tall, wide = out.shape
    x, lean = int(random.integers(wide // 3, 2 * wide // 3)), random.choice((-1, 1))
    for row in range(WALK - 1, tall):
        at = x + lean * ((row + 1) // 2)
        out[row, at] = 0.8
        out[row, at + 1] += 0.7

    return out


def laid_slabs(tones, labels, stones, spec, seed):
    """Every slab over the wall's tones, and the shade it throws on the first stones under it."""
    random = np.random.default_rng(seed)
    height, width = tones.shape
    field = noise((width, 64), (7, 3), seed) + noise((width, 64), (3, 2), seed + 1) * 0.35
    out = tones.copy()
    for name, box in stones.of('cap'):
        left, top, wide, tall = box
        art = slab(box, spec, field, random)
        if wide > 24 and random.random() < spec['cracked']:
            art = cracked(art, random)

        columns = np.arange(left, left + wide) % width
        mine = labels[top:top + tall, columns] == name
        out[top:top + tall, columns] = np.where(mine, art, out[top:top + tall, columns])
        shade_under(out, (columns, top + tall), spec['gap'])

    return out


def shade_under(out, place, gap):
    """A dark line and under it two steps of shade, hard edged, as deep as a slab juts out."""
    columns, row = place
    for down, dark in ((0, 1.5), (1, 1.5), (2, 0.7), (3, 0.7), (4, 0.7)):
        at = row + gap + down
        if at < len(out):
            out[at, columns] = np.maximum(out[at, columns] - dark, 0.4)
