"""A zone's rock where a ride leaves it behind: a ledge that ends along whole stones, its top lit and mossed, the shade it
throws on the shaft beyond; and the shaft's own wall ending over an open recess in a brow hung with drips. Never a dither."""
import numpy as np

from pd_kit_cave import ROCK
from pd_kit_drips import spikes
from pd_kit_matter import noise
from pd_rides_fields import KITS
from pd_rides_matter import edges, middles

MOSS = [(38, 46, 28), (56, 68, 36), (82, 94, 48), (112, 122, 62)]
CAST = (0.62, 0.5, 0.36, 0.2)
SOOT = (22, 17, 17)


def heights_of(up, x, world):
    """How high over the zone's first row the middle of each pixel's own stone lies, as the cave's kit lays them."""
    field = KITS['cave']()[0]
    tall, wide = field['stone'].shape
    row, column = (-up) % tall, (x + world) % wide
    middle = middles(field)[1][field['stone'][row, column]]

    return up + (row - middle + tall / 2) % tall - tall / 2


def ledge(pixels, up, x, world, high, seed):
    """`pixels` kept up to the stones that lie under `high`, a line of rows that wanders."""
    width = up.shape[1]
    wave = noise((width, 8), (34, 8), seed)[0] * 15 + noise((width, 8), (10, 8), seed + 1)[0] * 6
    kept = (heights_of(up, x, world) < high + wave[None]) & (up > 0)
    kept[1:] |= kept[:-1]
    out = np.zeros_like(pixels)
    out[kept] = pixels[kept]
    rim(out, kept)
    mossed(out, kept, seed)
    cast(out, kept)

    return out


def rim(pixels, kept):
    ends = edges(kept)
    under = np.zeros_like(kept)
    under[1:] = ends['over'][:-1]
    pixels[ends['right'], :3] *= 0.45
    pixels[under & kept, :3] = pixels[under & kept, :3] * 1.12 + 5
    pixels[ends['left'], :3] = pixels[ends['left'], :3] * 1.15 + 6
    pixels[ends['over'], :3] = pixels[ends['over'], :3] * 0.5 + np.array(ROCK[5]) * 0.55


def mossed(pixels, kept, seed):
    """In clumps on what lies open to the drip, a few rows down the stone's face."""
    width = kept.shape[1]
    wet = noise((width, 8), (13, 8), seed + 2)[0] + noise((width, 8), (3, 8), seed + 3)[0] * 0.5
    for row, column in zip(*np.nonzero(edges(kept)['over'])):
        long = int(np.clip(round(wet[column] * 4.5 - 0.5), 0, 7))
        for down in range(long):
            if row + down < len(kept) and kept[row + down, column]:
                pixels[row + down, column, :3] = MOSS[3 if down == 0 else 2 if down < long / 2 else 1 if down < long - 1 else 0]


def cast(pixels, kept):
    """Its shade on what stands behind it, in four steps, to the right as the light has it."""
    for step, dark in enumerate(CAST, 1):
        thrown = np.zeros_like(kept)
        thrown[: -step or None, step // 2:] = kept[step:, : kept.shape[1] - step // 2]
        spot = thrown & (pixels[..., 3] == 0)
        pixels[spot] = (*SOOT, 255 * dark)


def brow(pixels, inside, bottom, seed):
    """The shaft's wall over a recess: what is `inside` ends under the rows `bottom` says for each column, dark in its
    shade, and the wall's own drips hang before it."""
    height, width = inside.shape
    rows = np.arange(height)[:, None]
    open_air = inside & (rows > bottom[None])
    pixels[inside & ~open_air] = 0
    deep = np.clip((rows - bottom[None]) / 16, 0, 1)
    pixels[open_air, :3] *= (0.42 + 0.58 * np.ceil(deep * 5) / 5)[open_air][:, None]
    rock, _ = spikes((256, 32), seed)
    for column in np.flatnonzero(inside.any(0)):
        strip = rock[2:, column % 256]
        for down in np.flatnonzero(~np.isnan(strip)):
            row = bottom[column] + 1 + down
            if row < height and inside[row, column]:
                pixels[row, column] = (*ROCK[int(np.clip(round(strip[down] - 1.2), 0, 3))], 255)

    return pixels


def brow_rows(width, line, high, seed):
    """Where such a wall ends, in rows of the picture: broken as rock breaks, a tooth here and there."""
    wave = noise((width, 8), (21, 8), seed)[0] * 7 + noise((width, 8), (6, 8), seed + 1)[0] * 3

    return np.round(line - high + wave).astype(int)
