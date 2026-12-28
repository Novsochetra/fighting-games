"""Tones and colours of a tile kit. A picture is worked out as tones, 0 the darkest colour of a kit's
ramp and 1 the next, and only becomes colours at the end (`paint`), so shade is a step down the ramp
and never a colour from outside the kit. Everything here goes round: right into left, foot into top."""
import numpy as np


def ramp(*colours):
    """Dark to light, from hex."""
    return np.array([[int(colour[i:i + 2], 16) for i in (1, 3, 5)] for colour in colours], float)


def paint(tones, colours):
    """Tones onto their ramp; NaN stays clear."""
    solid = ~np.isnan(tones)
    steps = np.clip(np.nan_to_num(tones).round().astype(int), 0, len(colours) - 1)
    out = np.zeros(tones.shape + (4,), np.uint8)
    out[solid, :3] = colours[steps[solid]]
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


def around(values, reach=1):
    """The eight neighbours of every pixel, or the four with `reach` 0."""
    steps = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    corners = [(1, 1), (1, -1), (-1, 1), (-1, -1)] if reach else []

    return np.stack([np.roll(values, step, (0, 1)) for step in steps + corners])


def calmed(tones, passes=1):
    """Lone pixels take the tone round them: what is left was meant. An edge against the air stays."""
    out = tones.copy()
    for _ in range(passes):
        steps = out.round()
        near = around(steps, 0)
        lone = (near != steps).all(0) & ~np.isnan(near).any(0)
        middle = np.sort(near, axis=0)[1]
        out[lone] = middle[lone]

    return out


def lay(under, over):
    """`over` on `under`: solid pixels cover, soft ones darken what is solid and add up on the clear."""
    over_alpha, under_alpha = over[..., 3:4] / 255.0, under[..., 3:4] / 255.0
    alpha = over_alpha + under_alpha * (1 - over_alpha)
    rgb = np.where(alpha > 0, (over[..., :3] * over_alpha + under[..., :3] * under_alpha * (1 - over_alpha))
                   / np.maximum(alpha, 1e-6), 0)

    return np.dstack([rgb, alpha * 255]).round().astype(np.uint8)


def stacked(*layers):
    out = layers[0]
    for layer in layers[1:]:
        out = lay(out, layer)

    return out
