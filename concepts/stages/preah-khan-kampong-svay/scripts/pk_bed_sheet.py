"""ChatGPT's `pk-ground-bed` at the game's size and in the baray's own colours: a pale crust, tan mud,
clay-brown bands. Its cracks are thinner and browner than another ground's joints, so it is halved here: the
cracks are found first, the speckle between them is calmed, and only then is it halved.
"""
from functools import cache

import numpy as np
from PIL import Image

from pk_sheet import LINE, PICTURES, keyed, light, onto, palette_of, regions, solid

# lightness -> colour: the crust and the mud, and the clay between two floods
CRUST = [(0, (24, 32, 39)), (40, (48, 52, 52)), (80, (98, 84, 66)), (120, (144, 118, 84)), (160, (180, 150, 108)),
         (200, (208, 181, 135)), (235, (230, 207, 163)), (255, (240, 223, 186))]
CLAY = [(0, (24, 32, 39)), (40, (52, 49, 48)), (70, (94, 70, 54)), (100, (129, 90, 64)), (130, (154, 112, 78)),
        (170, (184, 144, 102)), (255, (222, 194, 150))]
# the shells and the slabs they lie on stay greyer than any mud, which is how they are told from it
CHALK = [(0, (24, 32, 39)), (40, (46, 54, 56)), (80, (92, 87, 76)), (120, (134, 121, 99)), (160, (170, 153, 122)),
         (200, (200, 183, 147)), (235, (224, 208, 172)), (255, (236, 223, 192))]
STRAW = [(0, (44, 50, 50)), (60, (84, 74, 58)), (110, (134, 112, 78)), (160, (180, 154, 106)), (205, (214, 190, 138)),
         (255, (236, 216, 168))]


def around(values, reach, outside):
    """Every pixel's square neighbourhood, laid flat on a last axis."""
    side = 2 * reach + 1
    padded = np.pad(values, reach, constant_values=outside)

    return np.lib.stride_tricks.sliding_window_view(padded, (side, side)).reshape(*values.shape, -1)


def cracks_of(values, deeper=26, least=8):
    """The lines of the drawing: much darker than the paint round them, and longer than a speck."""
    paint, tone = solid(values), light(values)
    near = np.sort(around(np.where(paint, tone, np.inf), 3, np.inf), axis=2)
    count = np.isfinite(near).sum(2)
    middle = np.take_along_axis(near, (np.maximum(count, 1) // 2)[..., None], axis=2)[..., 0]
    lines = paint & ((tone < LINE) | (tone < middle - deeper))
    for left, top, right, bottom, size in regions(lines):
        if size < least:
            lines[top:bottom, left:right] = False

    return lines


def calmed(values, lines):
    """Each pixel between the lines takes the middle one, by lightness, of the nine round it."""
    rock = solid(values) & ~lines
    near = around(np.where(rock, light(values), np.inf), 1, np.inf)
    middle = np.isfinite(near).sum(2) // 2
    order = np.argsort(near, axis=2, kind='stable')
    picked = np.take_along_axis(order, np.minimum(middle, 8)[..., None], axis=2)[..., 0]
    rows, columns = np.indices(rock.shape)
    down = np.clip(rows + picked // 3 - 1, 0, rock.shape[0] - 1)
    across = np.clip(columns + picked % 3 - 1, 0, rock.shape[1] - 1)

    return np.where(rock[..., None], values[down, across], values)


def fours(part):
    """A picture's pixels four by four, each square of them one pixel to be."""
    height, width = part.shape[0] // 2, part.shape[1] // 2
    squares = part[:height * 2, :width * 2].reshape(height, 2, width, 2, -1).transpose(0, 2, 1, 3, 4)

    return squares.reshape(height, width, 4, -1)


def halved_by(values, lines):
    """Of each four pixels the darkest where two are a crack's, else the middle one of the rock."""
    blocks, paint, lined = fours(values), fours(solid(values))[..., 0], fours(lines)[..., 0]
    tone = np.where(paint, light(blocks), 999)
    rock = np.where(lined, 998, tone)
    middle = np.maximum((paint & ~lined).sum(2), 1) // 2
    of_rock = np.take_along_axis(np.argsort(rock, axis=2, kind='stable'), middle[..., None], axis=2)[..., 0]
    picked = np.where(lined.sum(2) >= 2, tone.argmin(2), of_rock)
    out = np.take_along_axis(blocks, picked[..., None, None], axis=2)[:, :, 0]
    out[paint.sum(2) < 2] = 0

    return out


@cache
def whole(colours=40):
    values = keyed(np.asarray(Image.open(PICTURES / 'pk-ground-bed-pixel.png').convert('RGB')).astype(float))

    return onto(values, palette_of([values], colours))


@cache
def painted(calm=True):
    """The halved sheet in the painter's own colours. Not calmed for small things, whose specks are their shape."""
    values = whole()
    lines = cracks_of(values)

    return halved_by(calmed(values, lines) if calm else values, lines)


def blades(box, least=70):
    """Reeds, tufts and roots: lines of light, where a crack is one of dark. Halved, their black outlines would eat
    them, so only the pale pixels are kept. `box` is on the halved sheet, as every box is."""
    left, top, right, bottom = (2 * at for at in box)
    band = whole()[top:bottom, left:right]
    pale = fours(solid(band) & (light(band) > least))[..., 0]
    blocks = fours(band)
    order = np.argsort(np.where(pale, -light(blocks), 1), axis=2, kind='stable')
    count = pale.sum(2)
    picked = np.take_along_axis(order, (np.maximum(count - 1, 0) // 2)[..., None], axis=2)
    out = np.take_along_axis(blocks, picked[..., None], axis=2)[:, :, 0]
    out[count < 2] = 0

    return out


def recoloured(values, steps):
    out = values.copy()
    out[solid(values), :3] = along(steps, light(values[solid(values)]))

    return out


def straw(values):
    return recoloured(values, STRAW)


def shelly(values):
    """The painter's shells, and what lies round them, as chalk."""
    return recoloured(values, CHALK)


def along(steps, tone):
    at, colours = [step[0] for step in steps], np.array([step[1] for step in steps], float)

    return np.stack([np.interp(tone, at, colours[:, i]) for i in range(3)], axis=-1)


def redness(paint):
    """How much of a colour is the painter's rust: 0 for his tan, 1 for his clay. Lines have none."""
    share = np.clip((0.68 - paint[:, 1] / np.maximum(paint[:, 0], 1)) / 0.14, 0, 1)

    return np.where(light(paint) < 45, 0, share)[:, None]


def mud(values, brown=1.0, dim=1.0):
    """The painter's oranges as dry mud. `brown`: how much of the clay's own colour its bands keep."""
    out = values.copy()
    paint = values[solid(values)][:, :3]
    tone, red = light(paint), redness(paint)
    clay = along(CLAY, tone)
    # a paler band keeps its place in the light, a step under the mud over it
    clay = clay * brown + along(CRUST, light(clay) * 1.02) * (1 - brown)
    out[solid(values), :3] = (along(CRUST, tone) * (1 - red) + clay * red) * dim

    return out
