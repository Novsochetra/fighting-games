"""The matter of the kits `pb-shrine`, `pb-deep` and `pb-summit`: tones on a
ramp, noise that wraps round, and what cleans a drawing up.

A drawing is an array of tones, 0 the darkest colour of its ramp, NaN clear. Tones stay fractions and
become colours only at the end (`paint`), so shade is always a step down the ramp, and every ramp ends
on deep teal or umber, never on black.
"""
import numpy as np



def ramp(*colours):
    """Dark to light, from hex."""
    return np.array([[int(colour[i:i + 2], 16) for i in (1, 3, 5)] for colour in colours], float)


def paint(tones, ramps, which=0):
    """Tones onto their ramp; `which` says pixel by pixel which of several ramps. NaN stays clear."""
    ramps = np.asarray(ramps)
    ramps = ramps[None] if ramps.ndim == 2 else ramps
    solid = ~np.isnan(tones)
    steps = np.clip(np.nan_to_num(tones).round().astype(int), 0, ramps.shape[1] - 1)
    out = np.zeros(tones.shape + (4,), np.uint8)
    out[solid, :3] = ramps[np.broadcast_to(which, tones.shape), steps][solid]
    out[solid, 3] = 255

    return out


def noise(size, lattice, seed):
    """Smooth noise from -1 to 1 that wraps both ways; `lattice` is how wide and tall a patch is."""
    width, height = size
    across, down = max(2, round(width / lattice[0])), max(2, round(height / lattice[1]))
    dots = np.random.default_rng(seed).uniform(-1, 1, (down, across))
    x, y = np.arange(width) * across / width, np.arange(height) * down / height
    column, row = x.astype(int), y.astype(int)
    ease = lambda part: part * part * (3 - 2 * part)
    right, below = ease(x - column)[None], ease(y - row)[:, None]
    at = lambda dy, dx: dots[np.ix_((row + dy) % down, (column + dx) % across)]
    upper = at(0, 0) * (1 - right) + at(0, 1) * right
    lower = at(1, 0) * (1 - right) + at(1, 1) * right

    return upper * (1 - below) + lower * below


def line(length, patch, seed):
    """Noise along one line, for an edge."""
    return noise((max(length, patch * 2), 8), (patch, 8), seed)[0][:length]


def calmed(tones, passes=1):
    """Lone pixels take the tone round them: what is left was meant. An edge against the air stays."""
    out = tones.copy()
    for _ in range(passes):
        steps = out.round()
        around = np.stack([np.roll(steps, shift, axis) for axis in (0, 1) for shift in (1, -1)])
        lone = (around != steps).all(0) & ~np.isnan(around).any(0)
        middle = np.median(around, axis=0)
        out[lone] = middle[lone]

    return out


def lay(under, over):
    """`over` on `under`: solid pixels cover, soft ones darken what is solid and add up on the clear."""
    over_alpha, under_alpha = over[..., 3:4] / 255.0, under[..., 3:4] / 255.0
    alpha = over_alpha + under_alpha * (1 - over_alpha)
    blended = over[..., :3] * over_alpha + under[..., :3] * under_alpha * (1 - over_alpha)
    rgb = np.where(alpha > 0, blended / np.maximum(alpha, 1e-6), 0)

    return np.dstack([rgb, alpha * 255]).round().astype(np.uint8)


def stacked(*layers):
    out = layers[0]
    for layer in layers[1:]:
        out = lay(out, layer)

    return out


def on_ramps(picture, ramps):
    """Solid pixels on the kit's own colours again, where a soft shade was laid over one."""
    out = picture.copy()
    colours = np.unique(np.concatenate([np.asarray(one).reshape(-1, 3) for one in ramps]), axis=0)
    solid = out[..., 3] == 255
    kinds, inverse = np.unique(out[solid][:, :3], axis=0, return_inverse=True)
    away = np.abs(kinds[:, None].astype(float) - colours[None]).sum(-1)
    out[solid, :3] = colours[away.argmin(1)][inverse.reshape(-1)]

    return out


def neighbours(solid):
    """The pixels a mask touches, corner to corner; its rows end at the top and foot, its columns wrap."""
    near = solid.copy()
    for down in (-1, 0, 1):
        moved = np.zeros_like(solid)
        rows = slice(max(0, down), len(solid) + min(0, down))
        moved[rows] = solid[slice(max(0, -down), len(solid) + min(0, -down))]
        near |= moved | np.roll(moved, 1, 1) | np.roll(moved, -1, 1)

    return near


def tidied(fringe, rows=6):
    """What hangs, without what floats: only pixels joined, corner to corner, to its first `rows`."""
    solid = fringe[..., 3] > 0
    held = solid & (np.arange(len(fringe)) < rows)[:, None]
    while True:
        near = neighbours(held) & solid
        if (near == held).all():
            break
        held = near

    out = fringe.copy()
    out[~held] = 0

    return out
