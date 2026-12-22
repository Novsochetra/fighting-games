"""Shores for the water zones' back layers: grass banks with what stands on them, and the broken
picture of it all on the water below."""
from functools import lru_cache

import numpy as np
from PIL import Image

from pd_back_water_kit import fixed_painting, picture_of, pixels_of
from pd_back_water_pieces import FIXES, RAW_WIDTH

HEIGHT = 216
CLAY = np.array([(56, 50, 40), (74, 65, 50), (90, 79, 60), (109, 96, 72)])


def blank(width, height=HEIGHT):
    return Image.new('RGBA', (width, height))


@lru_cache(maxsize=None)
def grass_strip(width):
    """The painted grass edge of the fields: rows of tufts, then its body down to the black."""
    pixels = pixels_of(fixed_painting('fields-mid', width, FIXES['fields-mid']))
    scale = width / RAW_WIDTH
    strip = pixels[round(618 * scale):round(656 * scale)]
    strip[strip[..., :3].max(-1) < 46] = 0
    # the brown specks among the tufts are the backdrop's last trace
    red, green = strip[..., 0].astype(int), strip[..., 1].astype(int)
    strip[(red > green) & (np.arange(len(strip))[:, None] < 13 * scale)] = 0

    return strip, round(13 * scale)


def risen(width, height, ends, chance):
    """How high the bank stands at each column: low at both ends, a little uneven between."""
    along = np.arange(width)
    shoulder = np.minimum(along + 1, width - along) / max(ends, 1)
    curve = np.sqrt(np.clip(1 - (1 - np.clip(shoulder, 0, 1)) ** 2, 0, 1))
    waves = np.interp(along, np.arange(0, width + 24, 12), chance.normal(0, 0.9, width // 12 + 3)[
        :len(np.arange(0, width + 24, 12))])

    return np.clip(np.round(curve * height + waves * (curve > 0.6)), 1, None).astype(int)


def clay_at(chance, shape):
    """Wet clay in level strata, darker toward the water."""
    rows, columns = shape
    depth = np.linspace(2.4, 0.4, rows)[:, None]
    grain = np.repeat(chance.normal(0, 0.55, (rows, columns // 5 + 2)), 5, axis=1)[:, :columns]

    return CLAY[np.clip(np.round(depth + grain), 0, len(CLAY) - 1).astype(int)]


def bank(width, height, grass=300, ends=22, seed=1):
    """A grass bank `width` across, its waterline the picture's last row, its top about `height`
    rows over it."""
    chance = np.random.default_rng(seed)
    strip, tufts = grass_strip(grass)
    start = int(chance.integers(0, strip.shape[1] - 1))
    tops = risen(width, height, ends, chance)
    tall = int(tops.max()) + tufts
    out = np.zeros((tall, width, 4))
    out[tufts:, :, :3] = clay_at(chance, (tall - tufts, width))
    out[..., 3] = (np.arange(tall)[:, None] >= tall - tops) * 255

    for x in range(width):
        column = strip[:, (start + x) % strip.shape[1]]
        top = tall - tops[x] - tufts
        room = column[:tall - top]
        shown = room[:, 3] > 0
        out[top:top + len(room), x][shown] = room[shown]
        out[:top + int(shown.argmax()), x] = 0

    out[-1, :, :3] *= 0.6

    return picture_of(out)


WOBBLE = [0, 0, 1, 1, 0, -1, -1, 0]


def reflected(picture, line, depth, tint, strength=0.6, squeeze=2, seed=3):
    """What stands over row `line`, upside down in the water below it: drawn together, broken by
    level gaps, and gone after `depth` rows."""
    chance = np.random.default_rng(seed)
    pixels = pixels_of(picture).astype(float)
    rows, columns = pixels.shape[:2]
    out = np.zeros_like(pixels)
    for down in range(min(depth, rows - line)):
        above = line - 1 - int(down * squeeze)
        if above < 0:
            break

        row = np.roll(pixels[above], WOBBLE[down % len(WOBBLE)] * (1 + down // 14), axis=0)
        fade = strength * (1 - down / depth) ** 0.6
        gaps = np.repeat(chance.random(columns // 7 + 2) < (0.5 if down % 4 == 3 else 0.04), 7)
        row[:, :3] = row[:, :3] * 0.62 + np.array(tint) * 0.38
        row[:, 3] *= fade * ~gaps[:columns]
        out[line + down] = row

    return picture_of(out.round())


def stood(canvas, things, line, tint, depth=40, strength=0.6):
    """Lays `things` ([picture, x, foot row], the farthest first) with their picture in the water
    from row `line` down."""
    group = blank(canvas.width, canvas.height)
    for picture, x, foot in things:
        pasted = blank(canvas.width, canvas.height)
        pasted.paste(picture, (x, foot - picture.height))
        group.alpha_composite(pasted)

    under = group.copy()
    under.paste((0, 0, 0, 0), (0, line, canvas.width, canvas.height))
    canvas.alpha_composite(reflected(under, line, depth, tint, strength))
    canvas.alpha_composite(group)

    return canvas


def paddy(canvas, x, y, across, tall, tones, seed=1):
    """A row of drowned rice, its foot on row `y`: blades of `tones` (dark, middle, light), thinner
    toward both ends, with open water where it has gone under."""
    chance = np.random.default_rng(seed)
    pixels = pixels_of(canvas)
    height = np.convolve(chance.random(across + 8), np.ones(9) / 9, 'valid')[:across]
    ends = np.minimum(np.arange(across) + 1, across - np.arange(across)) / 14
    for step in range(across):
        share = height[step] * min(ends[step], 1)
        column = x + step
        if share < 0.34 or not 0 <= column < canvas.width:
            continue

        rise = max(1, round(tall * min(share * 1.6, 1) * chance.uniform(0.6, 1.1)))
        tone = tones[int(chance.choice(3, p=[0.35, 0.45, 0.2]))]
        pixels[y - rise:y, column] = (*tone, 255)
        pixels[y - 1, column] = (*tones[0], 255)
        pixels[y + chance.integers(1, 3), column] = (*tones[0], 90)

    return picture_of(pixels)


def dike(canvas, x, y, across, tones, seed=1):
    """A field's grass edge far off: two level rows, its light one broken, thin at both ends."""
    chance = np.random.default_rng(seed)
    pixels = pixels_of(canvas)
    for step in range(across):
        column = x + step
        end = min(step, across - 1 - step)
        if not 0 <= column < canvas.width or (end < 8 and chance.random() > end / 8):
            continue

        pixels[y, column] = (*tones[2 if chance.random() < 0.6 else 1], 255)
        pixels[y + 1, column] = (*tones[0], 255)
        if chance.random() < 0.22:
            pixels[y - 1, column] = (*tones[1], 255)

    return picture_of(pixels)


def glints(canvas, spots, colour, seed=5, alpha=190):
    """Short level dashes of sky light: `spots` are [x, y, across, count]."""
    chance = np.random.default_rng(seed)
    pixels = pixels_of(canvas)
    for x, y, across, count in spots:
        for _ in range(count):
            left = x + int(chance.integers(0, max(across, 1)))
            row = y + int(chance.integers(-2, 3))
            long = int(chance.integers(3, 12))
            pixels[row, max(left, 0):left + long] = (*colour, alpha)

    return picture_of(pixels)
