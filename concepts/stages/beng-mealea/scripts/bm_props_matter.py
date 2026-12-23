"""What every prop is made of: a drawing keeps how light each pixel is (0 to 1, NaN clear) apart from
the ink it is in, so one drawing is painted in the light of any zone.

    crate = blank(30, 28)
    put(crate, board(30, 8, seed=3), 'new_timber', 0, 0)
    painted(crate, 'field')
"""
from dataclasses import dataclass

import numpy as np
from PIL import Image

from bm_inks import BY_ZONE, SHADE, SHARED, SHINING, WATERS, in_light

DARK = 0.0


@dataclass
class Drawing:
    light: np.ndarray
    ink: np.ndarray

    @property
    def width(self):
        return self.light.shape[1]

    @property
    def height(self):
        return self.light.shape[0]


def blank(width, height):
    return Drawing(np.full((height, width), np.nan), np.full((height, width), '', dtype='U12'))


# under the leaves pale things would go as green as the stone behind them, and the old boards that drop
# must be told from it at once: these take only half of the field's light
HALF_LIT = {('field', ink) for ink in ('old_timber', 'tarp', 'lotus')}


def ramp_of(ink, zone):
    if ink in BY_ZONE:
        return BY_ZONE[ink][zone]

    if (zone, ink) in HALF_LIT:
        return ((SHARED[ink] + in_light(SHARED[ink], zone)) / 2).round()

    if ink in SHARED:
        return in_light(SHARED[ink], zone)

    return {**SHINING, **WATERS}[ink]


def window(size, spot, patch):
    """The part of a patch laid at `spot` that falls on a picture of `size`, and where it falls."""
    (width, height), (x, y) = size, spot
    tall, wide = patch.shape
    left, top = min(max(0, x), width), min(max(0, y), height)
    right, foot = max(left, min(width, x + wide)), max(top, min(height, y + tall))

    return (slice(top, foot), slice(left, right)), (slice(top - y, foot - y), slice(left - x, right - x))


def put(drawing, patch, ink, x=0, y=0):
    """A patch of light in one ink, over what is there. Its NaN lets that through."""
    onto, part = window((drawing.width, drawing.height), (round(x), round(y)), patch)
    seen = ~np.isnan(patch[part])
    drawing.light[onto][seen] = patch[part][seen]
    drawing.ink[onto][seen] = ink

    return drawing


def lay(drawing, other, x=0, y=0):
    onto, part = window((drawing.width, drawing.height), (round(x), round(y)), other.light)
    seen = ~np.isnan(other.light[part])
    drawing.light[onto][seen] = other.light[part][seen]
    drawing.ink[onto][seen] = other.ink[part][seen]

    return drawing


def cropped(drawing, box):
    left, top, right, foot = box

    return Drawing(drawing.light[top:foot, left:right].copy(), drawing.ink[top:foot, left:right].copy())


def tight(drawing):
    rows, columns = np.nonzero(~np.isnan(drawing.light))

    return cropped(drawing, (columns.min(), rows.min(), columns.max() + 1, rows.max() + 1))


def cleared_at(drawing, mask):
    drawing.light[mask] = np.nan
    drawing.ink[mask] = ''

    return drawing


def drawn(rows, legend):
    """A small thing pixel by pixel: each letter of `rows` is an (ink, light) of `legend`."""
    out = blank(max(map(len, rows)), len(rows))
    for y, row in enumerate(rows):
        for x, letter in enumerate(row):
            if letter in legend:
                out.ink[y, x], out.light[y, x] = legend[letter]

    return out


def edge_of(drawing):
    """The pixels that touch the air."""
    solid = np.pad(~np.isnan(drawing.light), 1)
    held = solid[:-2, 1:-1] & solid[2:, 1:-1] & solid[1:-1, :-2] & solid[1:-1, 2:]

    return solid[1:-1, 1:-1] & ~held


def outlined(drawing, but=()):
    """The outer pixels at the dark end of the ink they are in. `but` names inks with no outline."""
    ring = edge_of(drawing) & ~np.isin(drawing.ink, but)
    drawing.light[ring] = DARK

    return drawing


def painted(drawing, zone):
    out = np.zeros((drawing.height, drawing.width, 4), np.uint8)
    for ink in np.unique(drawing.ink[~np.isnan(drawing.light)]):
        mine = (drawing.ink == ink) & ~np.isnan(drawing.light)
        ramp = ramp_of(str(ink), zone)
        steps = np.clip((drawing.light[mine] * (len(ramp) - 1)).round().astype(int), 0, len(ramp) - 1)
        out[mine, :3] = ramp[steps]
        out[mine, 3] = 255

    return Image.fromarray(out)


def grounded(picture, zone, depth=2):
    """The picture on its contact shadow, `depth` rows of it, only under what touches the ground."""
    pixels = np.asarray(picture)
    foot = (pixels[-3:, :, 3] > 0).any(0)
    # nothing one can see under a lone blade or crumb
    foot &= np.roll(foot, 1) | np.roll(foot, -1)
    out = np.zeros((picture.height + depth, picture.width, 4), np.uint8)
    out[:picture.height] = pixels
    for row in range(depth):
        inner = foot.copy()
        for _ in range(row * 2):
            inner = inner & np.roll(inner, 1) & np.roll(inner, -1)

        out[picture.height + row, inner] = (*SHADE[zone], 150 - 60 * row)

    return Image.fromarray(out)
