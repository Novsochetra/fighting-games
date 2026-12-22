"""A raider's painting at one pixel per painted pixel, and the pieces cut from it. A piece keeps the
painting's own coordinates: 1024 across, one painted pixel is 8."""
import numpy as np
from PIL import Image, ImageDraw

from sp_raiders_paths import PAINTED

ART = 8


def is_magenta(rgb):
    r, g, b = (rgb[..., i].astype(int) for i in range(3))

    return (r > 120) & (b > 90) & (g < 90) & (r - g > 80) & (b - g > 50)


def painting(name):
    """the painting at one pixel per painted pixel, its magenta cleared"""
    raw = np.array(Image.open(PAINTED / name).convert('RGB')).astype(int)
    size = raw.shape[0] // ART
    out = np.zeros((size, size, 4), float)
    for y in range(size):
        for x in range(size):
            block = raw[y * ART + 2:y * ART + 6, x * ART + 2:x * ART + 6].reshape(-1, 3)
            kept = block[~is_magenta(block)]
            if len(kept) > 8:
                out[y, x] = (*np.median(kept, axis=0), 255)

    return dim_rim(clear_magenta_rim(out))


def clear_magenta_rim(art):
    r, g, b, a = (art[..., i] for i in range(4))
    pink = (a > 0) & (r > g * 1.7 + 12) & (b > g * 1.6 + 12) & (b > 40) & (np.abs(r - b) < 90) & (r + b > 110)
    near = np.zeros_like(pink)
    clear = a == 0
    near[1:] |= clear[:-1]
    near[:-1] |= clear[1:]
    near[:, 1:] |= clear[:, :-1]
    near[:, :-1] |= clear[:, 1:]
    art[pink & near] = 0

    return art


def dim_rim(art):
    """the paintings' bright cyan rim, brought down to the game's quiet cool shade"""
    r, g, b, a = (art[..., i] for i in range(4))
    cyan = (a > 0) & (g > r * 1.25 + 8) & (b > r * 1.25 + 8) & (g > 70)
    light = (0.3 * r + 0.59 * g + 0.11 * b)[cyan] / 255
    for i, (low, high) in enumerate(((26, 92), (40, 134), (54, 140))):
        art[..., i][cyan] = low + (high - low) * light

    return art


def inside(polygon, size=128):
    mask = Image.new('L', (size * 4, size * 4), 0)
    ImageDraw.Draw(mask).polygon([(x * 4 / ART, y * 4 / ART) for x, y in polygon], fill=255)

    return np.array(mask.resize((size, size), Image.BOX)) > 127


def piece(art, polygon, less=()):
    keep = inside(polygon)
    for other in less:
        keep &= ~inside(other)

    out = art.copy()
    out[~keep] = 0

    return out


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def copy_over(art, box, shift, only=None):
    """paint over `box` with what lies `shift` away, where `only` says"""
    x0, y0, x1, y1 = (v // ART for v in box)
    dx, dy = (v // ART for v in shift)
    source = art[y0 + dy:y1 + dy, x0 + dx:x1 + dx].copy()
    target = art[y0:y1, x0:x1]
    where = np.ones(target.shape[:2], bool) if only is None else only[y0:y1, x0:x1]
    target[where] = source[where]


def without_glare(art):
    """bare skin whose edge the painting lit cream, for an arm that is going to turn"""
    r, g, b, a = (art[..., i] for i in range(4))
    glare = (a > 0) & (r > 238) & (g > 205) & (b < 205) & (r > b + 45)
    art[glare, :3] = (242, 164, 98)

    return art
