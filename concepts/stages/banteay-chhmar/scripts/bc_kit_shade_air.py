"""Light and air for the shaded kits' back walls: a wall taken back behind the fight, a shaft of light in
flat steps, the warm round a lamp. Every wall keeps to one short palette at the end."""
import numpy as np
from PIL import Image

from bc_fit import folded
from bc_kit_shade_matter import noise


def into_air(picture, tone, share):
    """The whole wall some way toward the tone of its air, so what fights before it stands out."""
    out = picture.astype(float)
    out[..., :3] += (np.array(tone, float) - out[..., :3]) * share

    return out.round().astype(np.uint8)


def tinted(picture, where, tone, share):
    """The pixels of `where` (0 to 1) lifted toward a light: the paler ones more than the dark joints."""
    out = picture.astype(float)
    pale = 0.45 + 0.55 * out[..., :3].mean(-1, keepdims=True) / 200
    much = np.asarray(where, float)[..., None] * share * pale
    out[..., :3] += (np.array(tone, float) - out[..., :3]) * np.clip(much, 0, 1)

    return np.clip(out, 0, 255).round().astype(np.uint8)


def warmed(picture, where, gain=(1.0, 0.5, 0.02)):
    """Lamplight on a wall: each pixel as many times brighter as the lamp reaches it, so joints stay dark."""
    out = picture.astype(float)
    lit = out[..., :3] * (1 + np.asarray(where, float)[..., None] * np.array(gain))
    out[..., :3] = np.clip(lit, 0, 250)

    return out.round().astype(np.uint8)


def shaft(size, head, foot, wides, seed):
    """A beam that comes in at `head` (x, row) and ends on the row of `foot`: how strongly it lights each
    pixel, in flat steps, its two edges paler, streaked along its own way."""
    width, height = size
    rows, x = np.arange(height)[:, None], np.arange(width)[None]
    share = np.clip((rows - head[1]) / (foot[1] - head[1]), 0, 1)
    middle = head[0] + (foot[0] - head[0]) * share
    half = (wides[0] + (wides[1] - wides[0]) * share) / 2
    across = (x - middle) / half
    streak = noise((512, 8), (26, 8), seed)[0][np.clip(((across + 1) * 120).astype(int), 0, 511)]
    level = np.select([np.abs(across) < 0.62, np.abs(across) < 1], [0.78, 0.42], 0) + np.where((np.abs(across) < 0.62) & (streak > 0.25), 0.22, 0)

    return np.where((rows >= head[1]) & (rows <= foot[1]), level * (1 - 0.35 * (1 - share)), 0)


def round_lamp(size, lamp, reach, seed):
    """How warm each pixel is round a lamp: four flat steps with uneven edges."""
    width, height = size
    y, x = np.mgrid[0:height, 0:width]
    far = np.hypot(x + 0.5 - lamp[0], (y + 0.5 - lamp[1]) * 1.15) / reach + noise(size, (7, 5), seed) * 0.09

    return np.select([far < 0.28, far < 0.5, far < 0.75, far < 1], [1.0, 0.66, 0.36, 0.16], 0)


def few(picture, colours=28):
    """The whole wall on one short palette, no two of its colours nearly the same."""
    return np.asarray(folded(Image.fromarray(picture), colours)).copy()
