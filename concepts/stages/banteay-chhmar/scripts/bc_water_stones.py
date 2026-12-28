"""Stones as they lie under clear water, drawn pixel by pixel (the way is Neak Pean's): rounded
boulders and squared blocks, a pale lit top, a warm flank and a slate-teal foot, never a black line."""
import numpy as np
from PIL import Image

# what is under the water, from its deepest shade to the light on its top
SHADE = (26, 62, 64)
LOW = (54, 86, 78)
FLANK = (122, 122, 96)
PALE = (190, 178, 136)
LIT = (236, 228, 188)
RAMP = [SHADE, LOW, FLANK, PALE, LIT]
LIGHT = np.array([0.3, 0.59, 0.11])


def blank(width, height):
    return np.zeros((height, width, 4), np.uint8)


def smooth(count, seed, reach):
    """A soft random line of about -1..1, `reach` px from one bump to the next."""
    rng = np.random.default_rng(seed)
    spots = np.arange(-reach, count + 2 * reach, reach)

    return np.interp(np.arange(count), spots, rng.uniform(-1, 1, len(spots)))


def boulder(width, height, seed):
    """A mask and a tone 0..4 for each of its pixels: rounder above than below, its light from the
    upper left."""
    ys, xs = np.mgrid[0:height, 0:width]
    across = (xs + 0.5) / width * 2 - 1
    down = (ys + 0.5) / height
    rough = smooth(width, seed, max(3, width // 4)) * 0.1
    solid = np.abs(across) ** 2.6 + np.clip(1 - down + rough[None], 0, 2) ** 2.4 < 1.02
    tones = np.zeros((height, width), int)
    for x in range(width):
        column = np.flatnonzero(solid[:, x])
        if not len(column):
            continue

        top, lean = column[0], across[0, x]
        depth = (np.arange(height) - top) / max(4, height - 1)
        shade = depth * 3.2 + max(0, lean - 0.15) * 1.5 + smooth(height, seed + x // 4, 4) * 0.28
        tones[:, x] = np.clip(np.round(3.7 - shade), 0, 3)
        lit = 2 if lean < -0.1 and width > 13 else 1
        tones[top : top + lit, x] = 4 if lean < 0.55 else 3

    sides = solid & ~(np.roll(solid, 1, 1) & np.roll(solid, -1, 1))
    tones[sides & (down[..., :] > 0.35)] = 0

    return solid, tones


def block(width, height, seed, lean=0):
    """A squared stone, its top course lit, a carved groove under it where it is tall enough."""
    rng = np.random.default_rng(seed)
    rise = np.round(np.arange(width) * lean / width).astype(int)
    solid = np.zeros((height + abs(lean), width), bool)
    tones = np.zeros_like(solid, int)
    for x in range(width):
        top = rise[x] - min(0, lean)
        solid[top : top + height, x] = True
        column = np.full(height, 2)
        column[: 2 if height > 6 else 1] = 4
        if height > 6:
            column[2] = 3
        if height > 9:
            column[4], column[5] = 1, 3
        column[-2:] = 1
        column[-1] = 0
        tones[top : top + height, x] = column

    tones[:, -2:] = np.minimum(tones[:, -2:], 1)
    tones[:, 0] = np.minimum(tones[:, 0], 3)
    for _ in range(max(1, width // 9)):
        x, row = int(rng.integers(1, width - 3)), int(rng.integers(3, max(4, height - 2)))
        tones[row, x : x + 2] = 1
    for x, down in ((0, 0), (width - 1, 0), (width - 1, 1)):
        if rng.random() < 0.7:
            edge = np.flatnonzero(solid[:, x])
            solid[edge[down], x] = False

    return solid, tones


def laid(canvas, stone, x, foot, ramp=RAMP):
    """Onto a strip that tiles sideways, its lowest row just above `foot`."""
    solid, tones = stone
    height, width = solid.shape
    for y in range(height):
        row = foot - height + y
        if 0 <= row < canvas.shape[0]:
            columns = np.flatnonzero(solid[y])
            canvas[row, (columns + x) % canvas.shape[1]] = [(*ramp[tone], 255) for tone in tones[y, columns]]


def hazed(share, into=(40, 104, 104)):
    """The ramp of what lies farther off in the water."""
    return [tuple(np.round(np.array(tone) * (1 - share) + np.array(into) * share).astype(int)) for tone in RAMP]


def sunk(picture, ramp=RAMP):
    """A painted thing as it looks lying in the lake: its own light and shade spread over the stones'
    ramp, its black lines teal, and the light on whatever of it lies open above."""
    pixels = np.asarray(picture.convert('RGBA')).copy()
    solid = pixels[..., 3] > 0
    light = pixels[..., :3] @ LIGHT
    levels = np.percentile(light[solid], [3, 30, 60, 86, 98])
    for part in range(3):
        pixels[..., part] = np.interp(light, levels, [tone[part] for tone in ramp])

    open_above = solid & ~np.vstack([np.zeros((1, solid.shape[1]), bool), solid[:-1]])
    pixels[open_above, :3] = ramp[3]
    under = np.vstack([np.zeros((1, solid.shape[1]), bool), open_above[:-1]]) & solid
    pixels[under & (light > levels[1]), :3] = ramp[4]
    pixels[~solid] = 0

    return Image.fromarray(pixels)
