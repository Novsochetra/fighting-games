"""What the dressing of the Dry Baray, the Causeway and the Moat shares: a painted thing by its
sheet number, brought to its size beside a hero of 30 w and held to the mission's colours, and a
few ways to draw what no painting gives, all in whole pixels.
"""
import colorsys
from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from bc_art import boxed, painting, pieces
from bc_fit import folded, shares, shrunk
from bc_key import cleared

COLOURS = 16
CLEAR = (0, 0, 0, 0)
INK = (24, 22, 32, 255)


def cut(name, index, **how):
    """The piece numbered `index` on the sheet of painting `name`."""
    return trim(pieces(painting(name, **how))[index])


def trim(picture):
    box = picture.getchannel('A').getbbox()

    return picture.crop(box) if box else picture


def sized(picture, height=None, width=None):
    """Smaller by whole colours, to a height or a width in world pixels, never larger."""
    if (height and height >= picture.height) or (width and width >= picture.width):
        return picture

    return trim(shrunk(folded(picture, COLOURS), width=width, height=height))


def blank(width, height):
    return Image.new('RGBA', (width, height), CLEAR)


def stack(width, height, items):
    """(picture, x, y) laid in order on a clear sheet; what reaches over an edge is left off."""
    out = blank(width, height)
    for picture, x, y in items:
        left, top = max(0, -x), max(0, -y)
        if left < picture.width and top < picture.height:
            out.alpha_composite(picture, (max(0, x), max(0, y)), (left, top))

    return out


def mirrored(picture):
    return picture.transpose(Image.FLIP_LEFT_RIGHT)


def hexed(colour):
    colour = colour.lstrip('#')

    return (*(int(colour[i:i + 2], 16) for i in (0, 2, 4)), 255)


def drawn(rows, inks):
    """A thing drawn by hand: one letter a pixel, '.' clear, `inks` the colour of each letter."""
    width = max(len(row) for row in rows)
    out = blank(width, len(rows))
    for y, row in enumerate(rows):
        for x, letter in enumerate(row):
            if letter != '.':
                out.putpixel((x, y), hexed(inks[letter]))

    return out


def lined(picture, ink=INK):
    """A dark line round the thing, one pixel out, so it reads before what it stands on."""
    out = blank(picture.width + 2, picture.height + 2)
    out.alpha_composite(picture, (1, 1))
    solid = np.asarray(out)[..., 3] > 0
    near = np.zeros_like(solid)
    near[1:] |= solid[:-1]
    near[:-1] |= solid[1:]
    near[:, 1:] |= solid[:, :-1]
    near[:, :-1] |= solid[:, 1:]
    values = np.asarray(out).copy()
    values[near & ~solid] = ink

    return Image.fromarray(values, 'RGBA')


def turned(red, green, blue):
    """Plum turns to slate-teal (to rust where it is warm), emerald to olive."""
    hue, light, fill = colorsys.rgb_to_hls(red / 255, green / 255, blue / 255)
    degrees = hue * 360
    if 255 <= degrees < 345 and fill > 0.08:
        degrees, fill = (205, fill * 0.7) if light < 0.45 or degrees < 310 else (14, fill)
    elif 105 <= degrees < 165 and fill > 0.3 and light > 0.14:
        degrees, fill = 80 + (degrees - 105) * 0.25, fill * 0.8
    else:
        return red, green, blue

    return tuple(round(part * 255) for part in colorsys.hls_to_rgb(degrees / 360, light, fill))


def tamed(picture):
    values = np.asarray(picture.convert('RGBA')).copy()
    solid = values[..., 3] > 0
    kinds, inverse = np.unique(values[solid][:, :3], axis=0, return_inverse=True)
    values[solid, :3] = np.array([turned(*kind) for kind in kinds])[inverse.ravel()]

    return Image.fromarray(values, 'RGBA')


def finished(picture):
    """The last step of every piece: hard edges, the mission's colours, 16 of them at most."""
    values = np.asarray(picture.convert('RGBA')).copy()
    values[values[..., 3] < 128] = 0
    values[values[..., 3] >= 128, 3] = 255

    # tamed after the fold, as a fold's mixed colour can be a plum again
    return tamed(folded(Image.fromarray(values, 'RGBA'), COLOURS))


def shifted(picture, rows, by):
    """The given rows moved sideways: the sway of cloth, a tail, a head."""
    out = picture.copy()
    for y in rows:
        line = picture.crop((0, y, picture.width, y + 1))
        out.paste(CLEAR, (0, y, picture.width, y + 1))
        out.alpha_composite(line, (max(0, by(y)), y), (max(0, -by(y)), 0))

    return out


ORDERED = Path(__file__).resolve().parents[1] / 'chatgpt'


@lru_cache
def ordered_sheet(name):
    return cleared(Image.open(ORDERED / f'{name}.png'))


def ordered(name, box, height):
    """A thing out of a picture ordered from ChatGPT, `box` in its own pixels, `height` in ours:
    each of our pixels takes the colour most of its share of the painting holds, never a blend."""
    part = trim(kept(ordered_sheet(name).crop(box)))
    part = folded(part, 40)

    return trim(shrunk(part, height=height))


def kept(picture, share=0.02):
    """Only the things of some size: a crumb of a neighbour in the box goes."""
    found = [piece for _, piece in boxed(picture, gap=4)]
    boxes = [box for box, _ in boxed(picture, gap=4)]
    weight = [int(np.asarray(piece)[..., 3].astype(bool).sum()) for piece in found]
    items = [(piece, box[0], box[1]) for piece, box, area in zip(found, boxes, weight) if area >= share * max(weight)]

    return stack(picture.width, picture.height, items)


def despeckled(picture, smallest=6):
    """Crumbs of fewer pixels than that go."""
    items = [(piece, box[0], box[1]) for box, piece in boxed(picture, gap=2, smallest=smallest)]

    return stack(picture.width, picture.height, items)


def swapped(picture, test, inks):
    """Pixels `test` picks take, by their brightness, one of `inks` (hex, dark to light)."""
    values = np.asarray(picture).copy()
    red, green, blue = (values[..., i].astype(int) for i in range(3))
    light = red * 3 + green * 6 + blue
    picked = test(red, green, blue) & (values[..., 3] > 0)
    if picked.any():
        low, high = light[picked].min(), light[picked].max()
        step = np.clip((light - low) * len(inks) // max(1, high - low + 1), 0, len(inks) - 1)
        for i, ink in enumerate(inks):
            values[picked & (step == i)] = hexed(ink)

    return Image.fromarray(values, 'RGBA')


def squeezed(picture, width, height):
    """Smaller across and down by different shares, as a long hull is made a cover: by whole colours,
    a dark line first."""
    values = np.asarray(folded(picture, COLOURS))
    across = np.array(shares(picture.width, width))
    down = np.array(shares(picture.height, height))
    kinds, inverse = np.unique(values.reshape(-1, 4), axis=0, return_inverse=True)
    inverse = inverse.reshape(values.shape[:2])
    held = np.stack([down @ (inverse == kind) @ across.T for kind in range(len(kinds))])
    clear = kinds[:, 3] == 0
    paint = held[~clear].sum(axis=0)
    out = kinds[np.where(clear[:, None, None], -1, held).argmax(axis=0)]
    out[paint < 0.5 * held.sum(axis=0)] = 0

    return trim(Image.fromarray(out.astype(np.uint8), 'RGBA'))


# (outline, shade, body, light)
WOOD = ('#241a20', '#5a3a2c', '#8a5c3c', '#c89460')
BAMBOO = ('#2a2420', '#7a5a2c', '#b48c40', '#ecca78')
ROPE = ('#241a20', '#8a6030', '#c49448', '#e8c074')
STONE = ('#22242c', '#4a5860', '#7c887c', '#b8bc9c')


def pole(pen, points, inks=WOOD, width=3):
    """A round stick along `points`: its dark line, its body, shade under and light over."""
    line, shade, body, light = (hexed(ink) for ink in inks)
    pen.line(points, fill=line, width=width + 2, joint='curve')
    pen.line(points, fill=body, width=width)
    if width > 1:
        pen.line([(x + width // 2, y + width // 2) for x, y in points], fill=shade)
        pen.line([(x - (width - 1) // 2, y - (width - 1) // 2) for x, y in points], fill=light)


def canvas(width, height):
    picture = blank(width, height)

    return picture, ImageDraw.Draw(picture)
