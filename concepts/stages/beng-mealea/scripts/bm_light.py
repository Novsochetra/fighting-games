"""A cut piece brought into its zone: its light and haze, its lit rim, and the colours that must not
stay in it. Fold with `onto` after these, once and last."""
import numpy as np
from PIL import Image

from bm_pieces import WEIGHTS

HERO_GREEN = np.array([0x24, 0xbe, 0x59])
HERO_REACH = 70


def split(image):
    pixels = np.asarray(image.convert('RGBA')).astype(float)

    return pixels[..., :3].copy(), pixels[..., 3]


def merged(rgb, alpha):
    out = np.dstack([np.clip(rgb, 0, 255), alpha]).round().astype(np.uint8)
    out[out[..., 3] == 0] = 0

    return Image.fromarray(out)


def graded(image, multiply=(1, 1, 1), saturation=1.0, lift=0):
    rgb, alpha = split(image)
    grey = (rgb @ WEIGHTS)[..., None]

    return merged((grey + (rgb - grey) * saturation) * np.array(multiply) + lift, alpha)


def toward(image, colour, share, rows=None):
    """Haze: `share` of the way to `colour`; `rows` (from, to, extra) adds more toward the foot."""
    rgb, alpha = split(image)
    amount = np.full(alpha.shape, float(share))
    if rows:
        start, end, extra = rows
        down = (np.arange(len(amount))[:, None] - start) / max(1, end - start)
        amount = amount + extra * np.clip(down, 0, 1)

    return merged(rgb + (np.asarray(colour) - rgb) * amount[..., None], alpha)


def shifted(solid, down, across):
    padded = np.pad(solid, 1)

    return np.roll(padded, (down, across), (0, 1))[1:-1, 1:-1]


def rimmed(image, colour, strength=0.55, side='left'):
    """The light's own edge: every top, and the side it falls on (the upper left here)."""
    rgb, alpha = split(image)
    solid = alpha > 0
    beside = shifted(solid, 0, 1 if side == 'left' else -1)
    lit = solid & (~beside | ~shifted(solid, 1, 0))
    rgb[lit] += (np.asarray(colour) - rgb[lit]) * strength

    return merged(rgb, alpha)


def without_black(image, outline, below=62):
    """Krea's near-black joints and holes eased into the zone's outline ink."""
    rgb, alpha = split(image)
    dark = np.clip(1 - rgb @ WEIGHTS / below, 0, 1)[..., None] ** 1.3

    return merged(rgb * (1 - dark) + np.asarray(outline, float) * dark, alpha)


def hue_of(rgb):
    """Hue in degrees and how much colour there is, 0 to 255."""
    most, least = rgb.max(-1), rgb.min(-1)
    chroma = most - least
    safe = np.maximum(chroma, 1e-6)
    red, green, blue = np.moveaxis(rgb, -1, 0)
    hue = np.where(most == red, ((green - blue) / safe) % 6, np.where(most == green, (blue - red) / safe + 2, (red - green) / safe + 4))

    return hue * 60, chroma


def purple(rgb, least=18):
    hue, chroma = hue_of(rgb)

    return (hue > 250) & (hue < 345) & (chroma > least)


def without_purple(image):
    """Violet and plum turned: the bluer half to slate-blue, the redder half to rust."""
    rgb, alpha = split(image)
    hue, _ = hue_of(rgb)
    red, green, blue = np.moveaxis(rgb, -1, 0)
    cool = purple(rgb, 12) & (hue <= 300)
    warm = purple(rgb, 12) & (hue > 300)
    slate = np.dstack([np.minimum(red, green), (green + blue) / 2, blue])
    rust = np.dstack([red, green, np.minimum(green, blue)])
    rgb = np.where(cool[..., None], slate, np.where(warm[..., None], rust, rgb))

    return merged(rgb, alpha)


def emerald(rgb):
    return np.sqrt(((rgb - HERO_GREEN) ** 2).sum(-1)) < HERO_REACH


def olive_leaves(image):
    """Leaves off the hero's emerald, to olive and gold-green."""
    rgb, alpha = split(image)
    red, green, blue = np.moveaxis(rgb, -1, 0)
    leaf = (green > red + 25) & (green > blue + 10)
    light = rgb.mean(-1)
    olive = np.dstack([light * 0.95 + 18, light * 1.08 + 14, light * 0.55])

    return merged(np.where(leaf[..., None], olive, rgb), alpha)
