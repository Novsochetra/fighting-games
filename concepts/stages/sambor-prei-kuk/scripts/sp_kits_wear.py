"""What time did to a painted wall: stones fallen out of it, and fig roots gripping it. Both wrap as it does."""
import numpy as np
from scipy import ndimage

from sp_kits_colour import SHADE, light, smooth_noise, stones_of

EARTH = np.array([0.42, 0.27, 0.27])


def even_rows(values, share=0.7):
    # a painting that darkens down its height is brought to one light, so its courses can go anywhere
    solid = light(values)
    rows = np.array([np.percentile(row, 70) for row in solid])
    soft = np.convolve(np.pad(rows, 8, mode='edge'), np.ones(17) / 17, mode='valid')

    return np.clip(values * ((np.median(soft) / soft) ** share)[:, None, None], 0, 255)


def seamed(values, share, seed):
    """Pale sand lies between the painted rocks everywhere: all but a `share` of it goes to dark earth, so what
    is left runs through the wall as a few long seams."""
    out = values.astype(float).copy()
    high, low = out.max(axis=2), out.min(axis=2)
    sand = (high - low < 0.55 * high) & (light(out) > 62) & (out[..., 0] > out[..., 2] + 12)
    out[sand & (smooth_noise(sand.shape, (8, 120), seed) < 1 - share)] *= EARTH

    return out


def inlaid(values, other, share, seed):
    """Level runs of another wall's stones (old footing brick) lying in this one, whole ones with a joint round
    them; `share` is how much of the wall they take."""
    stones, count = stones_of(other)
    here = smooth_noise(stones.shape, (14, 130), seed) > 1 - share
    index = range(1, count + 1)

    ys, xs = np.mgrid[:stones.shape[0], :stones.shape[1]]
    low, high = (ndimage.minimum(ys, stones, index), ndimage.maximum(ys, stones, index))
    left, right = (ndimage.minimum(xs, stones, index), ndimage.maximum(xs, stones, index))
    whole = (high - low < 14) & (right - left < 40)
    inside = ndimage.mean(here, stones, index) > 0.6

    mine = np.isin(stones, np.flatnonzero(whole & inside) + 1)
    around = ndimage.binary_dilation(np.tile(mine, (3, 3)), structure=np.ones((3, 3)))
    around = around[stones.shape[0]:2 * stones.shape[0], stones.shape[1]:2 * stones.shape[1]]
    out = np.where(around[..., None], SHADE * 0.8, values)

    return np.where(mine[..., None], other, out)


def fallen(values, share, seed):
    """A share of the stones gone, mostly side by side: a dark hole with a little light on its foot."""
    stones, count = stones_of(values)
    random = np.random.default_rng(seed)
    height, width = stones.shape
    ys, xs = np.mgrid[:height, :width]

    out = values.astype(float).copy()
    spots = random.uniform((0, 0), (height, width), (max(1, round(share * 40)), 2))
    for one in np.unique(stones[stones > 0]):
        mine = stones == one
        y, x = ys[mine].mean(), xs[mine].mean()
        near = min(np.hypot((y - top + height / 2) % height - height / 2, (x - left + width / 2) % width - width / 2) for top, left in spots)
        if near < random.uniform(4, 17) and np.ptp(ys[mine]) < 40 and np.ptp(xs[mine]) < 40:
            foot = ys[mine].max()
            out[mine] = SHADE * 0.75 + values[mine] * 0.12
            out[mine & (ys == foot)] = SHADE * 1.5 + values[mine & (ys == foot)] * 0.25

    return out


def root_way(start, long, random, lean):
    # from one spot down the wall, in slow bends
    x, y = start
    for i in range(long):
        yield x, y, i / long
        lean = np.clip(lean * 0.985 + random.normal(0, 0.13), -0.9, 0.9)
        x += lean
        y += 1


def laid_root(out, ways, thick, tones):
    height, width = out.shape[:2]
    bright, body, shade = (np.array(tone, float) for tone in tones)
    for x, y, along in ways:
        wide = max(1, round(thick * min(1, (1 - along) * 1.7, along * 6 + 0.4)))
        row = round(y) % height
        left = round(x)
        for step in (1, 2):
            at = (left + wide - 1 + step) % width
            out[row, at] = SHADE + (out[row, at] - SHADE) * (0.25 if step == 1 else 0.6)

        for step in range(wide):
            share = (step + 0.5) / wide
            tone = bright if share < 0.34 and wide > 1 else shade if share > 0.74 and wide > 2 else body
            out[row, (left + step) % width] = tone


def gripped(values, spec, seed):
    """`spec`: (how many, shortest, longest, how thick) and the bark's three tones."""
    random = np.random.default_rng(seed)
    count, low, high, thick = spec['many']
    out = values.astype(float).copy()
    height, width = out.shape[:2]
    for i in range(count):
        start = ((i + random.uniform(0.1, 0.9)) * width / count, random.uniform(0, height))
        long = int(random.integers(low, high))
        way = list(root_way(start, long, random, random.choice((-0.5, -0.2, 0.2, 0.5))))
        for _ in range(int(random.integers(1, 4))):
            x, y, _ = way[int(random.integers(long // 8, long * 2 // 3))]
            fork = root_way((x, y), long // 3, random, random.choice((-0.9, 0.9)))
            laid_root(out, list(fork), thick * 0.55, spec['bark'])

        laid_root(out, way, thick * random.uniform(0.7, 1.1), spec['bark'])

    return out
