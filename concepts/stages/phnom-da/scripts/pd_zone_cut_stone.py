"""What lies on the Laterite Cut's stone: a lit edge, moss, wet stains, hanging grass and shade. A wall is a picture as tall as the screen, its columns the zone's
offsets less its own left edge."""
import numpy as np
from PIL import Image, ImageFilter

from pd_hill_kit import HEIGHT, dithered, flipped, picture_of, rgba
from pd_hill_stone import grass_strip, lay

MOSS = np.array([(48, 54, 28), (70, 78, 36), (94, 102, 46), (124, 130, 62)], float)
LEAF = [(34, 42, 26), (58, 70, 34), (86, 98, 44), (118, 128, 58), (154, 158, 80)]


def tops_of(steps, width):
    """The row each column's stone starts at, from `(left, right, top)` steps; none is HEIGHT."""
    tops = np.full(width, HEIGHT)
    for left, right, top in steps:
        tops[max(left, 0):right] = np.minimum(tops[max(left, 0):right], top)

    return tops


def shifted(solid, down, across):
    rows, columns = solid.shape
    out = np.zeros_like(solid)
    out[max(down, 0):rows + min(down, 0), max(across, 0):columns + min(across, 0)] = solid[
        max(-down, 0):rows - max(down, 0), max(-across, 0):columns - max(across, 0)]

    return out


def edged(picture):
    """Lit where it stands open to the upper left, dark where it ends to the right."""
    pixels = rgba(picture)
    solid = pixels[..., 3] > 0
    lit = solid & (~shifted(solid, 1, 0) | ~shifted(solid, 0, 1))
    away = solid & (~shifted(solid, 0, -1) | ~shifted(solid, 0, -2))
    pixels[lit, :3] = pixels[lit, :3] * 1.25 + 14
    pixels[away, :3] *= 0.6

    return picture_of(pixels)


def soft_noise(shape, grain, seed):
    rng = np.random.default_rng(seed)
    small = Image.fromarray((rng.random((shape[0] // grain + 3, shape[1] // grain + 3)) * 255).astype(np.uint8))
    big = small.resize((small.width * grain, small.height * grain), Image.BICUBIC)

    return np.asarray(big)[:shape[0], :shape[1]] / 255


def mossed(picture, steps, seed, reach=34, most=0.75):
    """Moss that starts under each step's lip and thins out down the face, in the joints first."""
    pixels = rgba(picture)
    rows, columns = pixels.shape[:2]
    depth = np.arange(rows)[:, None] - tops_of(steps, columns)[None]
    grown = soft_noise((rows, columns), 9, seed) * 0.8 + soft_noise((rows, columns), 3, seed + 1) * 0.4
    share = np.clip(1 - depth / reach, 0, 1) * most + grown - 0.92
    solid = (pixels[..., 3] > 0) & (depth >= 0)
    light = pixels[..., :3] @ np.array([0.3, 0.59, 0.11])
    joint = light < 58
    mossy = solid & (dithered((rows, columns), np.clip(share * 2.4 + joint * 0.25 * (share > 0), 0, 1)) > 0)
    tone = np.clip(light / 38, 0, 3.4).astype(int)
    pixels[mossy, :3] = MOSS[np.clip(tone, 0, 3)][mossy]

    return picture_of(pixels)


def streaked(picture, spots, colour=(40, 22, 22), strength=0.45):
    """Wet stains that run down from `(x, top, wide, tall)`, ragged at their foot."""
    pixels = rgba(picture)
    for x, top, wide, tall in spots:
        rng = np.random.default_rng(x * 7 + top)
        for column in range(max(x, 0), min(x + wide, pixels.shape[1])):
            from_side = min(column - x, x + wide - 1 - column) / max(wide / 2, 1)
            reach = int(tall * (0.35 + 0.65 * from_side) * rng.uniform(0.7, 1.05))
            rows = slice(max(top, 0), min(top + reach, HEIGHT))
            fade = np.linspace(strength, strength * 0.35, rows.stop - rows.start)[:, None]
            pixels[rows, column, :3] += (np.array(colour, float) - pixels[rows, column, :3]) * fade

    return picture_of(pixels)


def leafed(strip):
    """The hanging grass in the cut's own olive."""
    pixels = rgba(strip)
    light = pixels[..., :3] @ np.array([0.3, 0.59, 0.11])
    pixels[..., :3] = np.array(LEAF, float)[np.clip(light / 34, 0, 4).astype(int)]

    return picture_of(pixels)


def tuft(strip, run, rng):
    """A run of hanging grass, no two columns as long, shortest at its two ends."""
    start = rng.randint(0, strip.width - run)
    pixels = np.asarray(strip.crop((start, 0, start + run, strip.height))).copy()
    for column in range(run):
        near = min(column, run - 1 - column) + 1
        pixels[min(3 + near * 2, rng.randint(7, strip.height)):, column] = 0
        if near < 3:
            pixels[:3 - near, column] = 0

    return Image.fromarray(pixels)


def grassy(scene, steps, rng, over=4, rest=0.3):
    """Grass along the steps' tops in runs of its own length, with bare stone between some."""
    strip = leafed(grass_strip())
    for left, right, top in steps:
        x = max(left - 1, 0)
        while right + 1 - x > 5:
            run = min(rng.randint(12, 44), right + 1 - x)
            if rng.random() > rest:
                blades = tuft(strip, run, rng)
                lay(scene, flipped(blades) if rng.random() < 0.5 else blades, x, top - over)
            x += run - rng.randint(0, 3)

    return scene


def shaded_under(picture, undersides, depth=30, strength=0.55, colour=(24, 12, 14)):
    """The shade something overhead throws on the wall: `(left, right, row)` of its underside."""
    pixels = rgba(picture)
    for left, right, row in undersides:
        rows = slice(row, min(row + depth, HEIGHT))
        fade = np.linspace(strength, 0, depth)[:rows.stop - rows.start, None, None]
        area = pixels[rows, max(left, 0):right, :3]
        pixels[rows, max(left, 0):right, :3] = area + (np.array(colour, float) - area) * fade

    return picture_of(pixels)


def darker(picture, shape):
    """`shape` is a grey picture, 255 where the wall keeps its light; its edges are softened."""
    share = np.asarray(shape.filter(ImageFilter.GaussianBlur(6))).astype(float)[..., None] / 255
    pixels = rgba(picture)
    pixels[..., :3] = pixels[..., :3] * share + np.array((20, 11, 12)) * (1 - share)

    return picture_of(pixels)
