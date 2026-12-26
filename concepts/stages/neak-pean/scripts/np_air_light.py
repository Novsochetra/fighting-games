"""Neak Pean's light: shafts, glints, leaf dapples, caustics on walls and under arches. Painted light
(`lighter`). The haze and what is broken on the far water are `np_air_far.py`'s."""
import numpy as np

from np_air_tools import glow, inked, picture
from np_water_light import strokes

GREEN_GOLD = (226, 236, 160)


def shaft(colour, top, foot, height, slope, peak, seed=1):
    """A beam falling to the right, broad at the foot: a flat body with brighter rays in it, each going
    out in steps on rows of its own."""
    rng = np.random.default_rng(seed)
    # the body in five strips of one tone, so its foot goes out ragged, then two rays over it
    cuts = np.concatenate([[0], np.cumsum(rng.uniform(0.14, 0.24, 4)), [1]])
    rays = [(left, right, 0.52, rng.uniform(0.7, 1)) for left, right in zip(cuts, cuts[1:])]
    first, second = rng.uniform(0.1, 0.34), rng.uniform(0.5, 0.74)
    rays += [(first, first + 0.18, 0.3, 0.98), (second, second + 0.1, 0.18, 0.88)]

    width = int(top + slope * height + foot)
    y = np.arange(height)[:, None].astype(float)
    x = np.arange(width)[None, :] + 0.5
    wide = top + (foot - top) * y / height
    across = (x - slope * y) / wide
    out = np.zeros((height, width))
    for left, right, tone, reach in rays:
        ends = height * reach * (1 - 0.15 * np.arange(4) - rng.uniform(0, 0.09, 4))
        share = sum((y < end).astype(float) for end in ends) / 4
        out += ((across >= left) & (across < right)) * tone * share * np.where(y < height * 0.05, 0.5, 1)

    return picture(colour, np.clip(out, 0, 1) * peak * 255)


# how much of a glint shows on each beat
GLINT_BEATS = (0.45, 0.8, 1, 0.6)


def star(frame, colour, which):
    """A glint on the water: a stroke of the painter's own net of light, which comes, stands and goes."""
    stroke = strokes()[which]
    out = np.zeros((5, stroke.shape[1]))
    out[2:4] = np.clip(stroke * 1.2, 0, 1) * GLINT_BEATS[frame]

    return picture(colour, np.ceil(out * 3 - 0.3).clip(0, 3) / 3 * 235)


def dapples(frame, seed, width=72, height=12, colour=(255, 244, 170)):
    """Spots of sun through leaves: flat ellipses that slide a pixel to and fro and fade by turns."""
    rng = np.random.default_rng(seed)
    y, x = np.mgrid[0:height, 0:width]
    out = np.zeros((height, width))
    for i in range(9):
        cx = 8 + (width - 16) * (i + rng.uniform(0.1, 0.9)) / 9
        cy, rx = rng.uniform(3, height - 4), rng.uniform(3, 8)
        when = rng.random()
        swing = np.sin(2 * np.pi * (frame / 8 + when))
        away = ((x - cx - 1.6 * swing) / rx) ** 2 + ((y - cy) / (rx * 0.42)) ** 2
        out = np.maximum(out, np.clip(1.5 - away, 0, 1) * (0.72 + 0.28 * swing))

    return glow(colour, out, 0.62, steps=3)


def net(frame, seed, size, cell, stretch=1.6):
    """The bright net water throws: the joins between drifting cells (as in the fx-caustics
    paintings), each cell's middle going round a little circle, so the loop has no jump."""
    width, height = size
    rng = np.random.default_rng(seed)
    across, down = max(2, width // cell), max(2, round(height * stretch / cell))
    spots = np.array([((i + rng.uniform(0.15, 0.85)) * width / across, (j + rng.uniform(0.15, 0.85)) * height / down,
                       rng.uniform(0, 2 * np.pi)) for i in range(across) for j in range(down)])

    turn = 2 * np.pi * frame / 8 + spots[:, 2]
    y, x = np.mgrid[0:height, 0:width]
    dx = x[..., None] - (spots[:, 0] + cell * 0.16 * np.cos(turn))
    dy = y[..., None] - (spots[:, 1] + cell * 0.1 * np.sin(turn))
    dx = (dx + width / 2) % width - width / 2
    far = np.sort(np.hypot(dx, dy * stretch), axis=-1)

    return np.clip(1.6 - (far[..., 1] - far[..., 0]), 0, 1)


def wall_caustics(frame, seed, width=96, height=56, peak=0.3):
    """The water's light thrown up a wall: a moving net, strongest low, no edge anywhere."""
    lines = net(frame, seed, (128, 64), 16)[:height, :width]
    y, x = np.mgrid[0:height, 0:width]
    away = ((x - width / 2) / (width / 2)) ** 2 + ((y - height * 0.66) / (height * 0.68)) ** 2
    fade = np.clip(1 - away, 0, 1) ** 0.6

    return glow((150, 240, 210), lines * fade, peak, steps=3)


def arch_caustics(frame, seed, width=64, height=14):
    """The same light on an arch's own stones: bright along their lower edge, gone a few rows up."""
    lines = net(frame, seed, (width, height), 11, 2.0)
    x = np.arange(width)[None, :]
    ends = np.clip(np.minimum(x, width - 1 - x) / 12, 0, 1)
    up = np.linspace(0.15, 1, height)[:, None]

    return glow((170, 244, 216), lines * ends * up * 1.2, 0.5, steps=3)


def build():
    out = {
        'air-shaft-green': shaft(GREEN_GOLD, 20, 44, 140, 0.34, 0.30, seed=6),
        'air-shaft-green-thin': shaft(GREEN_GOLD, 8, 16, 128, 0.34, 0.34, seed=9),
        'air-mote': inked(['a'], {'a': (255, 244, 200, 190)}),
    }
    for frame in range(4):
        out[f'air-star-{frame}'] = star(frame, (196, 232, 212), 4)
        out[f'air-star-gold-{frame}'] = star(frame, (250, 214, 126), 5)

    for frame in range(8):
        out[f'air-dapple-a-{frame}'] = dapples(frame, 31)
        out[f'air-dapple-b-{frame}'] = dapples(frame, 57)
        out[f'air-caustwall-{frame}'] = wall_caustics(frame, 61)
        out[f'air-caustarch-{frame}'] = arch_caustics(frame, 73)

    return out
