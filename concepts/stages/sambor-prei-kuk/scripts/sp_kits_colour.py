"""The colours of a kit: its paintings brought to one light and one shade, its stones told apart so the eye
finds calm places in a wall, and one palette for all of its pieces.
"""
import numpy as np
from PIL import Image
from scipy import ndimage

import sp_art

WEIGHTS = np.array([0.3, 0.59, 0.11])
# the paintings' own darkest is navy: every kit's is this blue-teal instead
SHADE = np.array([22, 36, 46], float)
SHADED = 62


def light(values):
    return values[..., :3] @ WEIGHTS


def graded(values, saturation=1.0, brightness=1.0, tint=(1, 1, 1), shade=SHADE):
    """`values` with or without alpha: its colours calmed, tinted, and its darks eased into the shade."""
    out = values.astype(float).copy()
    rgb = out[..., :3]
    grey = light(rgb)[..., None]
    rgb = (grey + (rgb - grey) * saturation) * brightness * np.array(tint)
    dark = np.clip(1 - light(rgb) / SHADED, 0, 1)[..., None] ** 1.3
    out[..., :3] = np.clip(rgb * (1 - dark) + np.asarray(shade, float) * dark, 0, 255)

    return out


def bleached(values, share, tint=(1.0, 0.97, 0.88)):
    """Warm brick turned toward pale stone by `share`: its colour taken out, its light raised and tinted."""
    out = values.astype(float).copy()
    rgb = out[..., :3]
    warm = np.clip((rgb[..., 0] - rgb[..., 2] - 14) / 40, 0, 1)[..., None] * share
    pale = (light(rgb)[..., None] * 1.18 + 14) * np.array(tint)
    out[..., :3] = np.clip(rgb * (1 - warm) + pale * warm, 0, 255)

    return out


def smooth_noise(size, patch, seed):
    """From 0 to 1, in patches about that many pixels (down, across) wide, wrapped both ways."""
    dots = np.random.default_rng(seed).normal(size=size)
    soft = ndimage.gaussian_filter(dots, np.array(patch) / 2, mode='wrap')
    ranks = soft.ravel().argsort().argsort().reshape(size)

    return ranks / ranks.max()


def joint_of(values):
    # how light a joint can be in this wall
    low, middle = np.percentile(light(values), (5, 60))

    return low + 0.36 * (middle - low)


def stones_of(values, joint=None):
    """Which stone each pixel is in, 0 for a joint; a stone over the picture's edge is one stone."""
    joint = joint_of(values) if joint is None else joint
    solid = ndimage.binary_opening(light(values) > joint, structure=np.ones((2, 2)))
    labels, count = ndimage.label(solid)
    same = np.arange(count + 1)
    meets = np.concatenate([np.stack([labels[0], labels[-1]], 1), np.stack([labels[:, 0], labels[:, -1]], 1)])
    for one, other in meets[(meets > 0).all(axis=1)]:
        same[same == same[one]] = same[other]

    return same[labels], count


def varied(values, joint=None, calm=0.45, patch=70, own=0.16, faded=None, seed=3):
    """A wall whose stones are not all told as loudly: each its own tone, whole stretches of them sunk toward
    the shade (`calm` at most), and a share of the stones (`faded`: [share, low, high]) turned to those tones."""
    out = values.astype(float).copy()
    joint = joint_of(values) if joint is None else joint
    stones, count = stones_of(values, joint)
    random = np.random.default_rng(seed)
    broad = smooth_noise(stones.shape, patch, seed + 1)
    sums = np.maximum(1, ndimage.sum(np.ones_like(broad), stones, range(count + 1)))
    level = ndimage.sum(broad, stones, range(count + 1)) / sums
    keep = 1 - calm * (1 - level) + random.normal(0, own, count + 1)
    keep = np.clip(keep, 0.3, 1.12)[stones]
    keep = np.where(stones == 0, 1 - calm * (1 - broad) * 0.8, keep)[..., None]

    if faded:
        share, low, high = faded
        leaf = out[..., 1] > out[..., 0] - 3
        chosen = (random.random(count + 1) < share)[stones] & (stones > 0) & ~leaf
        tone = np.clip((light(out) - joint) / (200 - joint), 0, 1)[..., None]
        out = np.where(chosen[..., None], np.array(low) + (np.array(high, float) - np.array(low)) * tone, out)

    return np.clip(SHADE + (out - SHADE) * keep, 0, 255)


def palette_from(pictures, colours=32, inks=()):
    # the fill has a hundred times a kerb's pixels, so each picture has the same say
    strips = []
    for values in pictures:
        flat = values.reshape(-1, values.shape[-1])
        solid = flat[flat[:, 3] > 0] if flat.shape[1] == 4 else flat
        take = np.random.default_rng(1).integers(0, len(solid), 24000)
        strips.append(solid[take, :3])

    joined = np.concatenate(strips).round().astype(np.uint8)
    solid = Image.fromarray(np.dstack([joined[None], np.full((1, len(joined)), 255, np.uint8)]))
    found = sp_art.palette_of([solid], colours - len(inks))

    return np.concatenate([found, np.array(inks, float).reshape(-1, 3)])


def onto(values, palette):
    """Every pixel in the nearest colour of the palette; clear pixels stay clear."""
    values = values if values.shape[-1] == 4 else np.dstack([values, np.full(values.shape[:2], 255.0)])
    flat = values[..., :3].reshape(-1, 3)
    near = np.concatenate([
        ((flat[i:i + 8192, None] - palette[None])**2).sum(axis=2).argmin(axis=1) for i in range(0, len(flat), 8192)
    ])

    out = np.zeros(values.shape, np.uint8)
    out[..., :3] = palette[near].reshape(*values.shape[:2], 3).round()
    out[..., 3] = np.where(values[..., 3] > 127, 255, 0)
    out[out[..., 3] == 0] = 0

    return out


def calmed(values):
    """Lone pixels take the colour of most of those round them: what stays was meant."""
    codes = values.astype(int) @ np.array([1 << 24, 1 << 16, 1 << 8, 1])
    shifts = [np.roll(codes, step, axis) for axis in (0, 1) for step in (1, -1)]
    lone = np.all([codes != other for other in shifts], axis=0)
    pairs = [(shifts[i] == shifts[j], i) for i in range(4) for j in range(i + 1, 4)]
    out = values.copy()
    for same, i in pairs:
        axis, step = divmod(i, 2)
        fixed = np.roll(values, 1 if step == 0 else -1, axis)
        out = np.where((lone & same)[..., None], fixed, out)

    return out
