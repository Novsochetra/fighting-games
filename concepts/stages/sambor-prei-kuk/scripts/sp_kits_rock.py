"""Rock drawn in its own beds, for a wall no painting holds whole: beds of sandstone of many heights, each
broken into boulders and blocks of its own lengths, every one a lit mass. It wraps both ways, and no block comes
round inside the picture, so a long cliff shows no pattern.
"""
import numpy as np
from scipy import ndimage

from sp_kits_lit import cracked, lit_mass, pitted, run_length, toned


def periodic(length, random, reach, waves=5):
    """A slow wave that comes round to its start, in whole pixels."""
    x = np.arange(length) / length * 2 * np.pi
    wave = sum(random.normal(0, 1) * np.sin(k * x + random.uniform(0, 6.3)) / k for k in range(1, waves + 1))

    return np.rint(wave / max(1e-6, np.abs(wave).max()) * reach * random.uniform(0.4, 1)).astype(int)


def bed_heights(height, tall, random):
    """Beds from `tall` (low, high) rows that fill the height exactly."""
    heights = []
    while sum(heights) < height:
        heights.append(int(random.integers(*tall)))

    heights[-1] -= sum(heights) - height
    if len(heights) > 1 and heights[-1] < tall[0] // 2:
        last = heights.pop()
        heights[-1] += last

    return heights


def nearest_before(places, at, length):
    """For every spot, which of the `places` (one row of them per place) lies nearest before it, going round."""

    return np.argmin((at[None] - places) % length, axis=0)


def beds_of(size, rock, random):
    """Each pixel's bed and how tall each bed is; their lines wander and come round."""
    height, width = size
    heights = bed_heights(height, rock['beds'], random)
    starts = np.cumsum([0, *heights[:-1]]) + int(random.integers(0, height))
    lines = np.array([start + periodic(width, random, rock.get('wander', 3)) for start in starts])
    rows = np.arange(height)[:, None].repeat(width, axis=1)

    return nearest_before(lines[:, None, :], rows, height), np.array(heights)


def warped(size, random, reach):
    # each pixel looks for its stone from a spot a little off, so no joint is ruled
    shift = [ndimage.gaussian_filter(random.normal(0, 1, size), 3, mode='wrap') for _ in range(2)]

    return [part / np.abs(part).max() * reach for part in shift]


def seeds(width, lengths, layers, random):
    """Where the stones of one bed sit: rows of them `lengths` apart, as many as go round once, and each one's
    row as a share of the bed's height from its middle."""
    xs, ys = [], []
    for layer in range(layers):
        steps = random.uniform(*lengths, int(width / lengths[0]) + 2)
        starts = np.cumsum(steps)
        starts = starts[starts < starts[0] + width - lengths[0] * 0.6]
        xs.extend(starts % width)
        ys.extend([(layer - (layers - 1) / 2) / layers] * len(starts))

    return np.array(xs), np.array(ys)


def stones_in(beds, heights, rock, random):
    """Each pixel's stone: the nearest of its bed's seeds, lengths stretched along the bed, joints warped."""
    height, width = beds.shape
    rows, columns = np.mgrid[:height, :width].astype(float)
    down, across = warped(beds.shape, random, rock.get('warp', 2.5))
    out = np.zeros(beds.shape, int)
    for bed, tall in enumerate(heights):
        mine = beds == bed
        middle = np.angle(np.exp(2j * np.pi * rows[mine] / height).mean()) / (2 * np.pi) * height
        layers = 2 if tall >= rock.get('split', 22) else 1
        xs, ys = seeds(width, rock['blocks'], layers, random)
        ys = middle + ys * tall
        dy = (rows[mine][None] + down[mine][None] - ys[:, None] + height / 2) % height - height / 2
        dx = (columns[mine][None] + across[mine][None] - xs[:, None] + width / 2) % width - width / 2
        out[mine] = bed * 100 + np.argmin(dx**2 * rock.get('stretch', 0.18) + dy**2, axis=0)

    return out


def rock_wall(spec, size, seed):
    """`spec['rock']`: bed heights, block lengths, the ramp from shade to light, how rough."""
    rock = spec['rock']
    random = np.random.default_rng(seed)
    beds, heights = beds_of(size, rock, random)
    stones = stones_in(beds, heights, rock, random)
    level = lit_mass(stones, toned(stones, beds, rock, random), rock)
    level = laminated(level, beds, stones, rock, random)
    level = cracked(pitted(stones, level, rock, random), stones, rock, random)
    level = fissured(level, rock, random)

    return painted(level, beds, rock, random)


def fissured(level, rock, random):
    """Long cracks that run down through several beds, the rock split by its own weight: dark, lit on their left."""
    out = level.copy()
    height, width = level.shape
    for _ in range(rock.get('fissures', 0)):
        y, x, lean = int(random.integers(height)), float(random.integers(width)), random.uniform(-0.25, 0.25)
        for _ in range(int(random.integers(30, 90))):
            column = int(round(x)) % width
            out[y % height, column] = rock.get('joint', 0.6)
            out[y % height, (column - 1) % width] += 1.2
            out[y % height, (column + 1) % width] -= 0.8
            y, x = y + 1, x + lean + random.uniform(-0.4, 0.4)

    return out


def laminated(level, beds, stones, rock, random):
    """Thin darker lines inside most beds, as sand was laid down: the bed's own wander, a few pixels apart."""
    height, width = beds.shape
    depth = run_length(beds, 0, 1)
    out = level.copy()
    for bed in range(beds.max() + 1):
        if random.random() > rock.get('laminae', 0):
            continue

        apart = int(random.integers(3, 7))
        wave = periodic(width, random, 2)[None] + int(random.integers(apart))
        lines = (beds == bed) & ((depth + wave) % apart == 0) & (depth > 1)
        out = np.where(lines & (stones == np.roll(stones, -1, 0)), out - rock.get('lamina', 1.0), out)

    return out


def painted(level, beds, rock, random):
    """Each bed in one of the rock's ramps (`ramps`, by `shares`): steps of light from the shade up."""
    ramps = np.array(rock['ramps'], float)
    chosen = random.choice(len(ramps), beds.max() + 1, p=rock.get('shares'))[beds]
    steps = np.clip(np.rint(level), 0, ramps.shape[1] - 1).astype(int)

    return ramps[chosen, steps]
