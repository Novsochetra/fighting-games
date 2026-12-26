"""One thing off a Neak Pean painting at the size it is seen: lifted whole, folded to few colours,
made smaller by whole colours (`shrunk`), its plum and emerald turned to the mission's own colours."""
from functools import lru_cache

import numpy as np
from PIL import Image

from np_art import labelled, painting, pieces, trimmed
from np_fit import folded, shrunk

LUMA = np.array([0.3, 0.59, 0.11])
COLOURS = 16


@lru_cache(maxsize=None)
def things(name):
    return pieces(painting(name))


def take(name, number, box=None):
    """Piece `number` of a painting, numbered as on the index sheets; `box` cuts a part of it."""
    piece = things(name)[number]

    return trimmed(piece.crop(box)) if box else piece


def sized(picture, width=None, height=None, colours=COLOURS):
    """Folded first, then made smaller; a size at or over its own leaves it as it was painted."""
    out = folded(picture, colours)
    if width and width < out.width:
        out = shrunk(out, width=width)
    elif height and height < out.height:
        out = shrunk(out, height=height)

    return trimmed(out)


def cut(name, number, width=None, height=None, box=None):
    return finished(sized(take(name, number, box), width, height))


def channels(pixels):
    return (pixels[..., i].astype(float) for i in range(3))


def tempered(picture):
    """No plum, no emerald, no black: shade goes to jade-teal or brown, leaves to olive and sage."""
    pixels = np.asarray(picture.convert('RGBA')).copy()
    red, green, blue = channels(pixels)
    solid = pixels[..., 3] > 0
    plum = solid & (red > green + 6) & (blue > green + 4)
    cold = plum & (blue >= red)
    warm = plum & (blue < red)
    pixels[..., 0][cold] = red[cold] * 0.65
    pixels[..., 1][cold] = np.maximum(green, (red + blue) / 2)[cold]
    pixels[..., 2][warm] = green[warm]

    red, green, blue = channels(pixels)
    emerald = solid & (green > red + 36) & (green > blue + 28)
    pixels[..., 0][emerald] = np.minimum(red + (green - red) * 0.45, 255)[emerald]
    pixels[..., 1][emerald] = (green * 0.9)[emerald]
    pixels[..., 2][emerald] = (blue * 0.55 + green * 0.18)[emerald]

    red, green, blue = channels(pixels)
    navy = solid & (blue > green + 10) & (blue > red + 16) & (pixels[..., :3] @ LUMA < 70)
    pixels[..., 1][navy] = (blue * 0.92)[navy]
    pixels[..., 2][navy] = green[navy] * 0.3 + blue[navy] * 0.7

    black = solid & (pixels[..., :3] @ LUMA < 21)
    pixels[black & (pixels[..., 0] > pixels[..., 2] + 5), :3] = (34, 21, 18)
    pixels[black & (pixels[..., 0] <= pixels[..., 2] + 5), :3] = (14, 29, 33)

    return Image.fromarray(pixels)


def despeckled(picture, smallest=3):
    pixels = np.asarray(picture).copy()
    labels, count = labelled(pixels[..., 3] > 0)
    sizes = np.bincount(labels.ravel(), minlength=count + 1)
    pixels[np.isin(labels, np.nonzero(sizes < smallest)[0])] = 0

    return trimmed(Image.fromarray(pixels))


def few(picture, most=COLOURS):
    """At most `most` colours, however the pieces of a made picture were put together."""
    pixels = np.asarray(picture.convert('RGBA'))
    solid = pixels[pixels[..., 3] > 0][:, :3]
    if len(np.unique(solid, axis=0)) <= most:
        return picture

    return folded(picture, most)


def finished(picture):
    return few(tempered(despeckled(picture)))


def outlined(picture, ink=(30, 24, 22), bare=105):
    """Lays the outline again where the smaller size lost it, above and beside what is light. Nothing
    goes under the foot."""
    pixels = np.pad(np.asarray(picture), ((1, 0), (1, 1), (0, 0)))
    solid = pixels[..., 3] > 0
    lit = solid & (pixels[..., :3].astype(float) @ LUMA > bare)
    ring = np.zeros(solid.shape, bool)
    for rows, columns in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        moved = np.roll(lit, (rows, columns), (0, 1))
        if rows == 1:
            moved[0] = False

        ring |= moved

    ring &= ~solid

    out = pixels.copy()
    out[ring] = (*ink, 255)

    return few(trimmed(Image.fromarray(out)))


def grounded(picture, rows=1, share=0.55):
    """A dark last row under what stands, in place of a shadow that would reach under its foot."""
    pixels = np.asarray(picture).astype(float)
    foot = pixels[-rows:]
    foot[..., :3] *= share
    foot[..., 2] += (foot[..., 3] > 0) * 6

    return few(Image.fromarray(np.clip(pixels, 0, 255).astype(np.uint8)))


def stand(name, number, width=None, height=None, box=None):
    return grounded(cut(name, number, width, height, box))


def recoloured(picture, stops, only=None, lift=0):
    """Puts a piece on a material's own ramp by brightness: `stops` are (brightness, rgb)."""
    pixels = np.asarray(picture.convert('RGBA')).copy()
    mask = pixels[..., 3] > 0
    if only is not None:
        mask &= only(pixels)

    bright = pixels[..., :3].astype(float) @ LUMA + lift
    levels = [level for level, _ in stops]
    toned = np.dstack([np.interp(bright, levels, [colour[i] for _, colour in stops]) for i in range(3)])
    pixels[mask, :3] = toned.round()[mask]

    return Image.fromarray(pixels)


def dry(picture, rows=9):
    """A painted drowned thing without the water drawn round its foot: the game lays its own."""
    pixels = np.asarray(picture).copy()
    red, green, blue = channels(pixels[-rows:])
    water = (blue > red + 12) & (green > red + 4) & (green + blue > 200)
    water |= (blue > red + 8) & (blue >= green) & (blue > 120)
    pixels[-rows:][water] = 0
    red, green, blue = channels(pixels[-4:])
    pixels[-4:][(red > 160) & (green > 190) & (blue > 175)] = 0

    return despeckled(Image.fromarray(pixels), 6)
