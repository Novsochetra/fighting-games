"""Light on drawn stone, as steps of a ramp from the shade's blue-teal (0) to the pale lit edge: every block a
mass lit from the upper left, its own tone, pitted and cracked. All of it wraps both ways.
"""
import numpy as np
from scipy import ndimage


def run_length(labels, axis, step):
    """How many pixels of the same block lie before each one, going `step` along `axis`, round the edge."""
    turned = np.moveaxis(labels, axis, 0)
    order = range(len(turned)) if step > 0 else range(len(turned) - 1, -1, -1)
    count = np.zeros(turned.shape, int)
    for _ in range(2):
        for i in order:
            before = (i - step) % len(turned)
            count[i] = np.where(turned[i] == turned[before], count[before] + 1, 0)

    return np.moveaxis(np.minimum(count, 999), 0, axis)


def toned(stones, beds, rock, random):
    """Each bed and each stone a tone of its own over a soft mottle, around the ramp's `body` step."""
    bed_tone = random.normal(0, rock.get('beds_vary', 0.7), beds.max() + 1)
    stone_tone = random.normal(0, rock.get('blocks_vary', 0.45), stones.max() + 1)
    mottle = ndimage.gaussian_filter(random.normal(0, 1, stones.shape), 1.1, mode='wrap')
    mottle = mottle / mottle.std()

    level = rock['body'] + bed_tone[beds] + stone_tone[stones] + mottle * rock.get('grain', 0.35)

    return sunk(level, beds, rock, random)


def sunk(level, beds, rock, random):
    """Some beds stand back under the one over them: darker, the top of them in that one's shadow."""
    back = random.random(beds.max() + 1) < rock.get('sunk', 0.3)
    under = run_length(beds, 0, 1)
    shadow = np.clip(1 - under / rock.get('cast', 4), 0, 1) * 2.2 + 0.9

    return level - np.where(back[beds], shadow, 0)


def joints_of(stones):
    # a stone's joint is drawn on its own lower and right side, where its shade is
    return (stones != np.roll(stones, -1, 0)) | (stones != np.roll(stones, -1, 1))


def heights_of(stones, round_off):
    """How far each pixel stands out of the wall: rising from the joints over `round_off` pixels, flat inside."""
    near = joints_of(stones) | (stones != np.roll(stones, 1, 0)) | (stones != np.roll(stones, 1, 1))
    height, width = stones.shape
    inside = ndimage.distance_transform_edt(np.tile(~near, (3, 3)))[height:2 * height, width:2 * width]

    return np.sqrt(np.minimum(inside, round_off) / round_off)


def lit_mass(stones, level, rock):
    """Lit from the upper left: each stone rounds off toward its joints, pale where it turns up and left,
    blue-teal where it turns down and right, darkening a little down its height, a dark joint round it."""
    raised = heights_of(stones, rock.get('round', 4))
    across = (np.roll(raised, -1, 1) - np.roll(raised, 1, 1)) / 2
    down = (np.roll(raised, -1, 0) - np.roll(raised, 1, 0)) / 2
    top, foot = run_length(stones, 0, 1), run_length(stones, 0, -1)
    out = level + (across + down * 1.3) * rock.get('light', 5.5) - top / (top + foot + 1) * rock.get('fall', 1.2)

    # a joint is never lighter than the stone it runs through, as in a bed that stands back in the shade
    return np.where(joints_of(stones), np.minimum(out, rock.get('joint', 0.6)), out)


def pitted(blocks, level, rock, random):
    """Holes worn in the stone: dark, their lower right lip catching the light; and a few pale grains."""
    out = level.copy()
    pits = random.random(blocks.shape) < rock.get('pits', 0.006)
    inside = blocks == np.roll(np.roll(blocks, -1, 0), -1, 1)
    pits &= inside & (out > 2)
    out[pits] -= 2.6

    lip = np.roll(np.roll(pits, 1, 0), 1, 1)
    out[lip] += 1.1
    grains = (random.random(blocks.shape) < rock.get('grains', 0.008)) & (out > 3)
    out[grains] += 1.3

    return out


def cracked(level, blocks, rock, random):
    """A share of the blocks split from their top by a thin crack running down at a slant, lit on its right."""
    out = level.copy()
    height, width = blocks.shape
    ys, xs = np.nonzero(run_length(blocks, 0, 1) == 1)
    for one in np.unique(blocks):
        if random.random() > rock.get('cracks', 0.3):
            continue

        mine = np.flatnonzero(blocks[ys, xs] == one)
        if len(mine) < 6:
            continue

        start = mine[int(random.integers(len(mine)))]
        y, x, lean = ys[start], float(xs[start]), random.uniform(-0.8, 0.8)
        for _ in range(int(random.integers(4, 13))):
            column = int(round(x)) % width
            if blocks[y % height, column] != one:
                break

            out[y % height, column] = rock.get('joint', 0.6)
            out[y % height, (column + 1) % width] += 0.9
            y, x = y + 1, x + lean

    return out
