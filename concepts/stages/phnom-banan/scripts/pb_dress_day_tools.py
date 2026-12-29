"""What the dressing of the river, the bridge, the stair and the cliff path is cut with.

A piece is a painting's part (`bit`, `box`), calmed of plum and emerald, made smaller by whole
colours when it must be, folded to 16 colours and saved with its foot on its last row. Every piece
is written down in `MADE`, from which the JavaScript tables are printed.
"""
import colorsys
from functools import lru_cache

import numpy as np
from PIL import Image

from pb_art import BACKDROPS, painting, pieces, labelled
from pb_fit import shrunk, folded

MADE = {}

# the paintings Pixelize reads wrongly on their own, at the width that is one painted pixel a pixel
WIDTHS = {'river-near': 392}


@lru_cache(maxsize=None)
def whole(name, keyed=True):
    return painting(name, width=WIDTHS.get(name), keyed=keyed)


@lru_cache(maxsize=None)
def bits(name):
    return tuple(pieces(whole(name)))


def bit(name, index):
    return bits(name)[index].copy()


def box(name, left, top, right, bottom):
    return trim(whole(name).crop((left, top, right, bottom)))


def trim(picture):
    found = picture.getchannel('A').getbbox()

    return picture.crop(found) if found else picture


def specks(picture, smallest):
    """Drops loose islands of fewer than `smallest` pixels, which are leftovers of the backdrop."""
    pixels = np.asarray(picture).copy()
    labels, count = labelled(pixels[..., 3] > 0)
    sizes = np.bincount(labels.ravel(), minlength=count + 1)
    pixels[(sizes[labels] < smallest) & (labels > 0)] = 0

    return Image.fromarray(pixels)


def calm(picture):
    """No plum and no emerald: plum turns to slate, bright green to olive, dark green to deep teal."""
    pixels = np.asarray(picture.convert('RGBA')).copy()
    solid = pixels[..., 3] > 0
    kinds, inverse = np.unique(pixels[solid][:, :3], axis=0, return_inverse=True)
    turned = np.array([calmed(colour) for colour in kinds], np.uint8).reshape(-1, 3)
    pixels[solid, :3] = turned[inverse.ravel()]

    return Image.fromarray(pixels)


def calmed(colour):
    hue, light, value = colorsys.rgb_to_hsv(*(int(part) / 255 for part in colour))
    degrees, sat = hue * 360, light

    if 255 < degrees < 345 and sat > 0.12:
        degrees, sat = 212, sat * 0.6
    elif 95 < degrees < 172 and sat > 0.4 and value > 0.42:
        degrees, sat = 78, sat * 0.85
    elif 95 < degrees < 150 and sat > 0.35:
        degrees, sat = 165, sat * 0.75
    else:
        return tuple(int(part) for part in colour)

    return tuple(round(part * 255) for part in colorsys.hsv_to_rgb(degrees / 360, sat, value))


def graded(picture, multiply=(1, 1, 1), saturation=1.0, lift=(0, 0, 0)):
    pixels = np.asarray(picture.convert('RGBA')).astype(float)
    rgb = pixels[..., :3]
    grey = (rgb @ np.array([0.3, 0.59, 0.11]))[..., None]
    rgb = (grey + (rgb - grey) * saturation) * np.array(multiply) + np.array(lift)
    out = np.dstack([np.clip(rgb, 0, 255), pixels[..., 3]]).round().astype(np.uint8)
    out[out[..., 3] == 0] = 0

    return Image.fromarray(out)


BARK = ((40, 30, 28), (70, 52, 40), (108, 84, 58), (146, 118, 80), (186, 160, 110), (224, 204, 148))
FROND = ((30, 40, 30), (56, 70, 36), (96, 104, 44), (144, 136, 56), (190, 170, 80), (228, 208, 120))
PALE_ROOT = ((48, 34, 28), (88, 60, 40), (134, 94, 56), (178, 134, 82), (214, 176, 112), (240, 214, 154))

LATERITE = ((40, 22, 22), (84, 36, 28), (128, 52, 32), (168, 76, 40), (200, 102, 52), (224, 136, 72))


def cool(hue, sat, value):
    """A green, teal, blue or grey pixel, as against the warm ones."""
    return sat < 0.18 or 55 <= hue <= 260


def ramped(picture, ramp, test=None):
    """Pixels that pass `test` repainted along `ramp`, dark to light as their brightness runs."""
    pixels = np.asarray(picture.convert('RGBA')).copy()
    chosen = [(y, x) for y, x in zip(*np.nonzero(pixels[..., 3]))
              if test is None or test(*hsv(pixels[y, x, :3]))]
    if not chosen:
        return picture

    light = np.array([pixels[y, x, :3] @ np.array([0.3, 0.59, 0.11]) for y, x in chosen])
    low, high = np.percentile(light, 2), np.percentile(light, 98)
    for (y, x), value in zip(chosen, light):
        step = (value - low) / max(high - low, 1) * (len(ramp) - 1)
        pixels[y, x, :3] = ramp[int(np.clip(round(step), 0, len(ramp) - 1))]

    return Image.fromarray(pixels)


def hsv(colour):
    hue, sat, value = colorsys.rgb_to_hsv(*(colour / 255))

    return hue * 360, sat, value


def small(picture, factor=None, width=None, height=None):
    """A picture made smaller by whole colours, its dark lines kept."""
    if factor is not None:
        width = max(1, round(picture.width * factor))
    base = folded(calm(picture), 16)

    return trim(shrunk(base, width=width, height=height))


def finish(picture, colours=16, smallest=3):
    return trim(folded(specks(calm(picture), smallest), colours))


def canvas(width, height):
    return Image.new('RGBA', (width, height))


def lay(under, picture, x, y):
    """Lays `picture` with its top left at (x, y), whatever falls outside being left out."""
    left, top = max(0, -x), max(0, -y)
    if left < picture.width and top < picture.height:
        under.alpha_composite(picture, (max(0, x), max(0, y)), (left, top))

    return under


def stand(under, picture, x, foot=None):
    """Lays `picture` with its lowest row on row `foot` of `under` (its last row by default)."""
    foot = under.height - 1 if foot is None else foot

    return lay(under, picture, x, foot + 1 - picture.height)


def mirrored(picture):
    return picture.transpose(Image.Transpose.FLIP_LEFT_RIGHT)


def keep(name, picture, group, **options):
    """Saves a still piece and writes it down under `group` with its table options."""
    picture = finish(picture)
    path = BACKDROPS / 'dress' / f'{name}.png'
    path.parent.mkdir(parents=True, exist_ok=True)
    picture.save(path, optimize=True)
    MADE[name] = {'group': group, 'frames': 0, 'size': picture.size, **options}

    return picture


def play(name, frames, group, period, **options):
    """Saves a piece that moves: its frames share one size and one palette, so its feet stay."""
    frames = same_size(frames)
    sheet = canvas(sum(frame.width for frame in frames), max(frame.height for frame in frames))
    for i, frame in enumerate(frames):
        stand(sheet, frame, sum(other.width for other in frames[:i]))
    one = folded(specks(calm(sheet), 2), 16)
    top = one.getchannel('A').getbbox()[1]

    left = 0
    for i, frame in enumerate(frames):
        cut = one.crop((left, top, left + frame.width, one.height))
        cut.save(BACKDROPS / 'dress' / f'{name}-{i}.png', optimize=True)
        left += frame.width
    size = (frames[0].width, one.height - top)
    MADE[name] = {'group': group, 'frames': len(frames), 'size': size, 'period': period, **options}


def stills(name, pictures, group, **options):
    """Poses of one thing, saved as `name-0` and on: one canvas and one palette, so that any of them
    can take another's place."""
    sheet = canvas(sum(picture.width for picture in pictures), pictures[0].height)
    left = 0
    for picture in pictures:
        lay(sheet, picture, left, 0)
        left += picture.width
    one = folded(specks(calm(sheet), 2), 16)
    top = one.getchannel('A').getbbox()[1]

    left = 0
    for i, picture in enumerate(pictures):
        cut = one.crop((left, top, left + picture.width, one.height))
        cut.save(BACKDROPS / 'dress' / f'{name}-{i}.png', optimize=True)
        MADE[f'{name}-{i}'] = {'group': group, 'frames': 0, 'size': cut.size, **options}
        left += picture.width


def same_size(pictures):
    """Frames of unlike size on one canvas each, centred, feet on the last row."""
    width = max(picture.width for picture in pictures)
    height = max(picture.height for picture in pictures)

    return [stand(canvas(width, height), picture, (width - picture.width) // 2) for picture in pictures]


def swayed(picture, shift, fixed=0.45, hung=False):
    """The far part of a piece leans `shift` pixels: the top of one that stands (its foot fixed),
    the bottom of one that hangs."""
    pixels = np.asarray(picture)
    out = np.zeros((picture.height, picture.width + 4, 4), np.uint8)
    for y in range(picture.height):
        reach = (y if hung else picture.height - 1 - y) / max(1, picture.height - 1)
        move = round(shift * max(0.0, reach - fixed) / (1 - fixed))
        out[y, 2 + move:2 + move + picture.width] = pixels[y]

    return Image.fromarray(out)


def sheared(picture, lean):
    """A whole thing leaning: each row moved by `lean` for every row it stands above the foot."""
    pixels = np.asarray(picture)
    spread = int(abs(lean) * picture.height) + 1
    out = np.zeros((picture.height, picture.width + spread, 4), np.uint8)
    for y in range(picture.height):
        move = round(lean * (picture.height - 1 - y))
        move = move if lean >= 0 else spread + move
        out[y, move:move + picture.width] = pixels[y]

    return trim(Image.fromarray(out))


def columns(picture, *spans):
    """The picture's column spans joined left to right: how a long thing is made shorter or longer."""
    parts = [picture.crop((left, 0, right, picture.height)) for left, right in spans]
    out = canvas(sum(part.width for part in parts), picture.height)
    left = 0
    for part in parts:
        out.alpha_composite(part, (left, 0))
        left += part.width

    return out


def rows(picture, *spans):
    parts = [picture.crop((0, top, picture.width, bottom)) for top, bottom in spans]
    out = canvas(picture.width, sum(part.height for part in parts))
    top = 0
    for part in parts:
        out.alpha_composite(part, (0, top))
        top += part.height

    return out


def tiled(picture, width=None, height=None):
    """The picture laid again and again to fill `width` by `height`."""
    out = canvas(width or picture.width, height or picture.height)
    for x in range(0, out.width, picture.width):
        for y in range(0, out.height, picture.height):
            lay(out, picture, x, y)

    return out


def noise(x, y, seed=0):
    value = (x * 374761393 + y * 668265263 + seed * 2246822519) & 0xFFFFFFFF
    value = ((value ^ (value >> 13)) * 1274126177) & 0xFFFFFFFF

    return ((value ^ (value >> 16)) & 0xFFFF) / 0xFFFF
