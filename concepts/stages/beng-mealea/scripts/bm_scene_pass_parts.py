"""What the gallery's wall is put together with: the kits' own stones as filling, ends broken off course
by course. Every x is an offset from the zone's left wall."""
import numpy as np
from PIL import Image

from bm_props_matter import Drawing, blank, lay
from bm_save import BACKDROPS
from bm_scene_pass_stone import WEIGHTS

LEFT, WIDE, TALL = -150, 1400, 216


def stones_of(name, base=0.42, bite=1.0):
    """A kit's wall as a drawing of slate: its stones, its joints and its moss, and none of its colour."""
    rgb = np.asarray(Image.open(BACKDROPS / f'fill-bm-{name}.png').convert('RGB')).astype(float)
    light = rgb @ WEIGHTS / 255
    even = light / np.median(light)
    red, green, blue = np.moveaxis(rgb, -1, 0)
    ink = np.full(light.shape, 'slate', dtype='U12')
    ink[(green > blue + 22) & (green >= red)] = 'moss'

    return Drawing(np.clip(base * even ** bite, 0, 1), ink)


def spread(texture, width, height, x=0, y=0):
    rows, columns = (np.arange(height) + y) % texture.height, (np.arange(width) + x) % texture.width

    return Drawing(texture.light[np.ix_(rows, columns)].copy(), texture.ink[np.ix_(rows, columns)].copy())


OVERSCAN = 8


def overscanned(image, rows=OVERSCAN):
    """A few rows more over the screen's top and under its foot, the nearest ones turned over: the picture is
    laid that much higher, and when the ground shakes its edge never shows."""
    pixels = np.asarray(image)

    return Image.fromarray(np.vstack([pixels[rows - 1::-1], pixels, pixels[:-rows - 1:-1]]))


def canvas():
    return blank(WIDE, TALL)


def at(drawing, part, x, y):
    """The part with its left edge at the offset `x` and its top on the row `y`."""
    return lay(drawing, part, x - LEFT, y)


def clear(drawing, mask):
    drawing.light[mask], drawing.ink[mask] = np.nan, ''

    return drawing


def courses(seed, sizes=(9, 15)):
    """The rows a wall breaks along, from the top of the screen to its foot."""
    random = np.random.default_rng(seed)
    out = [int(random.integers(-8, 0))]
    while out[-1] < TALL:
        out.append(out[-1] + int(random.integers(*sizes)))

    return out, random


def broken(drawing, line, seed, side='left', reach=9, worn=False):
    """The wall gone on one `side` of `line` (an offset for each row), a stone at a time, the light that
    comes in there on every end that is left; `worn`, each has lost its corners too."""
    rows, random = courses(seed)
    x = np.arange(WIDE) + LEFT
    for top, foot in zip(rows, rows[1:]):
        band = np.s_[max(0, top):min(TALL, foot)]
        if band.start >= band.stop:
            continue

        edge = round(line((top + foot) / 2) + random.uniform(-reach, reach))
        gone = x < edge if side == 'left' else x > edge
        drawing.light[band][:, gone], drawing.ink[band][:, gone] = np.nan, ''
        end = edge - LEFT if side == 'left' else edge - LEFT - 1
        for step, light in enumerate((0.92, 0.7) if side == 'left' else (0.3, 0.36)):
            column = end + (step if side == 'left' else -step)
            if 0 <= column < WIDE:
                lit = ~np.isnan(drawing.light[band][:, column])
                drawing.light[band][lit, column] = light

        if worn:
            chipped(drawing, (end, band.start, band.stop), side, random)

    return lipped(drawing)


def chipped(drawing, end, side, random):
    """The two corners of a stone's end knocked off, by a different bite each, and a flake out of its face."""
    column, top, foot = end
    inward = 1 if side == 'left' else -1
    for row, down in ((top, 1), (foot - 1, -1)):
        bite = int(random.integers(1, 5))
        for step in range(bite):
            for across in range(bite - step + int(random.integers(0, 2))):
                y, x = row + step * down, column + across * inward
                if top <= y < foot:
                    drawing.light[y, x], drawing.ink[y, x] = np.nan, ''

    flake = int(random.integers(top + 2, max(top + 3, foot - 3)))
    for x in (0, 1):
        spot = np.s_[flake:flake + 2, column + x * inward]
        drawing.light[spot], drawing.ink[spot] = np.nan, ''

    beside = np.s_[flake:flake + 2, column + 2 * inward]
    drawing.light[beside] = np.where(np.isnan(drawing.light[beside]), np.nan, 0.86)


def lipped(drawing, light=0.8):
    """Every top that lies open takes the light, every underside is dark."""
    solid = ~np.isnan(drawing.light)
    above, below = np.roll(solid, 1, 0), np.roll(solid, -1, 0)
    above[0], below[-1] = True, True
    top, under = solid & ~above, solid & ~below
    drawing.light[top] = np.maximum(drawing.light[top], light)
    drawing.light[under] = 0.05

    return drawing


def grown(mask):
    return np.logical_or.reduce([mask] + [np.roll(mask, step, (0, 1)) for step in ((1, 0), (-1, 0), (0, 1), (0, -1))])
