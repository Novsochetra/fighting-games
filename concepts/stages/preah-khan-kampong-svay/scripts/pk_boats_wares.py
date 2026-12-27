"""Sacks and baskets for the raiders' second cart, on the fine pixels of its timber: each a rounded body lit by the low
sun on the right, the cloth in folds from its tied neck, the baskets woven over and under. Used by `pk_boats_load.py`.
"""
import numpy as np

from pk_boats_lib import blank, over, ringed

JUTE = [(38, 42, 48), (70, 62, 58), (112, 88, 66), (158, 126, 84), (194, 158, 106), (224, 192, 134), (248, 224, 170)]
RICE = [(50, 54, 58), (92, 84, 76), (140, 120, 94), (184, 160, 120), (214, 192, 146), (238, 220, 176), (252, 240, 206)]
CANE = [(38, 36, 42), (74, 54, 48), (118, 78, 50), (154, 104, 58), (188, 134, 74), (218, 168, 98), (244, 206, 138)]
CORD = [(92, 52, 44), (150, 84, 56), (200, 124, 74)]
GRAIN = [(176, 148, 104), (214, 190, 140), (240, 222, 176), (252, 242, 212)]
# the sun: low, on the right, a little before the picture
SUN = np.array([0.62, -0.42, 0.66])


def lit(normal, ramp, grain=0.0):
    """The step of a ramp for each surface normal; `grain` pushes a pixel one way or the other."""
    share = np.clip((normal @ SUN) * 0.7 + 0.27 + grain, 0, 0.999)

    return np.array(ramp)[(share * len(ramp)).astype(int)]


def body(width, height, belly=2.6, sag=0.12):
    """A full round body: which pixels it takes, and the way each of them faces."""
    ys, xs = np.mgrid[0:height, 0:width]
    down = (ys + 0.5) / height
    # wider low down, where what is in it lies
    half = (width / 2) * (1 - sag + sag * np.sin(np.clip(down, 0, 1) * np.pi * 0.62))
    x = (xs + 0.5 - width / 2) / half
    y = down * 2 - 1
    out = np.abs(x) ** belly + np.abs(y) ** belly
    deep = np.sqrt(np.clip(1 - out, 0, 1))
    normal = np.stack([np.sign(x) * np.abs(x) ** 1.4, np.sign(y) * np.abs(y) ** 1.6, 0.35 + deep], -1)
    normal /= np.linalg.norm(normal, axis=-1, keepdims=True)

    return out <= 1, normal, x, down


def filled(mask, colours):
    out = blank(mask.shape[1], mask.shape[0])
    out[mask, :3] = colours[mask]
    out[mask, 3] = 255

    return out


def sack(width, height, seed, ramp=JUTE):
    """A full sack: folds run down from its neck and fade out over the belly, its ears stand up over the cord."""
    rng = np.random.default_rng(seed)
    mask, normal, x, down = body(width, height)
    fan = x / (0.35 + down)
    folds = np.sin(fan * (7 + seed % 3) + seed) * np.clip(0.62 - down, 0, 1) * 0.34
    # the cloth creases once more where it stands
    folds += np.where((down > 0.8) & (np.sin(x * 11 + seed) > 0.4), -0.1, 0)
    weave = (rng.random(mask.shape) < 0.16) * -0.07
    out = np.pad(filled(mask, lit(normal, ramp, folds + weave)), ((5, 0), (0, 0), (0, 0)))
    tie(out, width // 2 + seed % 3 - 1, ramp)

    return ringed(np.pad(out, ((1, 1), (1, 1), (0, 0))))


def tie(out, middle, ramp):
    """The neck: a cord round it, and over that the mouth of the cloth in two ears."""
    for step, (row, half) in enumerate(((5, 4), (4, 3), (3, 2))):
        for column in range(-half, half + 1):
            tone = CORD[1 + (column > 0)] if step == 1 else ramp[min(6, 3 + (column > 0) + (column > half - 2))]
            out[row, middle + column] = (*tone, 255)
    for column, top in ((-4, 1), (-3, 0), (-2, 1), (-1, 2), (1, 1), (2, 0), (3, 0), (4, 1)):
        for row in range(top, 3):
            out[row, middle + column] = (*ramp[2 if column < 0 and row else 5 if column > 1 else 4], 255)


def basket(width, height, seed, lid=True):
    """Cane woven over and under uprights, a rolled rim, and a lid with a knob, or grain heaped in it."""
    mask, normal, x, down = body(width, height, belly=3.4, sag=0.2)
    ys, xs = np.mgrid[0:height, 0:width]
    upright = np.round((np.arcsin(np.clip(x, -1, 1)) / np.pi + 0.5) * (width / 3)).astype(int)
    row = ys // 2
    weave = np.where((upright + row) % 2 == 0, 0.1, -0.08) + np.where(ys % 2 == 1, -0.07, 0)
    out = filled(mask, lit(normal, CANE, weave))
    out = np.pad(out[2:], ((9, 0), (1, 1), (0, 0)))
    rim(out, 8, width)
    if lid:
        lidded(out, width)
    else:
        heaped(out, width, seed)

    return ringed(np.pad(out, ((1, 1), (1, 1), (0, 0))))


def rim(out, row, width):
    for column in range(width + 2):
        x = (column - (width + 1) / 2) / (width / 2 + 1)
        tone = CANE[int(np.clip(3 + 3 * x + (column % 3 == 0), 1, 6))]
        out[row, column] = (*tone, 255)
        out[row + 1, column] = (*CANE[int(np.clip(1 + 2 * x, 0, 3))], 255)


def lidded(out, width):
    """A low cone of cane rings under a knob."""
    middle = (width + 1) / 2
    for up in range(6):
        half = middle - 1 - up * middle / 7.5
        for column in range(int(middle - half), int(middle + half) + 1):
            x = (column - middle) / half
            tone = 3.2 + 2.6 * x - (up % 2) * 1.3
            out[7 - up, column] = (*CANE[int(np.clip(tone, 0, 6))], 255)
    for column, tone in ((-1, 3), (0, 5), (1, 6)):
        out[1, int(middle) + column] = (*CANE[tone], 255)


def heaped(out, width, seed):
    """White rice over the rim, uneven as it was poured."""
    rng = np.random.default_rng(seed)
    middle, reach = (width + 1) / 2, width / 2 - 1
    for column in range(int(middle - reach), int(middle + reach) + 1):
        x = (column - middle) / reach
        top = 8 - int(round((1 - abs(x) ** 1.7) * 5 + rng.random() * 0.8))
        for row in range(top, 8):
            tone = 2 + (row == top) + (x > 0.2) * 0.6 - (x < -0.4) - (rng.random() < 0.2)
            out[row, column] = (*GRAIN[int(np.clip(tone, 0, 3))], 255)


def burst(width, seed):
    """A sack that has come down and split: the cloth fallen in, and its rice in a heap where it ran out."""
    rng = np.random.default_rng(seed)
    out = blank(width + 16, 13)
    mask, normal, x, _ = body(width, 9)
    slack = np.sin(x * 9 + seed) * 0.24
    over(out, filled(mask, lit(normal, JUTE, slack)), 1, 3)
    middle, reach = width + 2, 12
    for column in range(middle - reach, middle + reach + 1):
        across = (column - middle) / reach
        high = int(round(8 * (1 - abs(across) ** 1.5) + rng.random() * 0.8))
        for row in range(12 - high, 12):
            tone = 1.7 + (row == 12 - high) + across * 0.8 - (rng.random() < 0.25) - (row > 10)
            out[row, column] = (*GRAIN[int(np.clip(tone, 0, 3))], 255)

    return ringed(np.pad(out, ((1, 1), (1, 1), (0, 0))))
