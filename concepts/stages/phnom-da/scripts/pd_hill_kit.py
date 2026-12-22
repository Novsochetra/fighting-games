"""Tools `pd_back_hill.py` composes the hill's backdrops with: standing pieces on a layer, light,
haze, silhouettes and one palette a layer."""
import numpy as np
from PIL import Image

from pd_art import labelled

HEIGHT = 216
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16


def canvas(width, height=HEIGHT):
    return Image.new('RGBA', (width, height), (0, 0, 0, 0))


def rgba(picture):
    return np.asarray(picture.convert('RGBA')).astype(float)


def picture_of(pixels):
    out = np.clip(pixels, 0, 255).round().astype(np.uint8)
    out[out[..., 3] == 0] = 0

    return Image.fromarray(out)


def flipped(picture):
    return picture.transpose(Image.FLIP_LEFT_RIGHT)


def stand(scene, piece, x, foot, flip=False):
    """Lays a piece with its left edge at x, its lowest row just above `foot`; what leaves the
    picture is left off."""
    piece = flipped(piece) if flip else piece
    scene.alpha_composite(piece, (max(x, 0), max(foot - piece.height, 0)),
                          (max(-x, 0), max(piece.height - foot, 0)))

    return scene


def dithered(shape, share):
    """1 where a 4x4 dither of `share` (a number or an array) is on."""
    rows, columns = shape
    pattern = np.tile(BAYER, (rows // 4 + 1, columns // 4 + 1))[:rows, :columns]

    return (np.broadcast_to(share, shape) > pattern).astype(float)


def hazed(picture, colour, amount, foot_amount=None, rows=(0, HEIGHT)):
    """Air between the eye and a layer: its colours go `amount` of the way to `colour`, up to
    `foot_amount` from the first of `rows` to the last."""
    pixels = rgba(picture)
    share = np.full(pixels.shape[0], float(amount))
    if foot_amount is not None:
        slope = np.clip((np.arange(pixels.shape[0]) - rows[0]) / (rows[1] - rows[0]), 0, 1)
        share = amount + (foot_amount - amount) * slope
    pixels[..., :3] += (np.array(colour, float) - pixels[..., :3]) * share[:, None, None]

    return picture_of(pixels)


def toned(picture, colours):
    """A picture's light and dark put on a ramp of colours, dark to light: silhouettes."""
    pixels = rgba(picture)
    light = pixels[..., :3] @ np.array([0.3, 0.59, 0.11])
    solid = pixels[..., 3] > 0
    low, high = np.percentile(light[solid], (4, 96))
    place = np.clip((light - low) / max(high - low, 1), 0, 0.999) * len(colours)
    pixels[..., :3] = np.array(colours, float)[place.astype(int)]

    return picture_of(pixels)


def fewer_colours(picture, colours):
    """One palette for the whole layer, no dither; alpha stays on or off."""
    pixels = np.asarray(picture.convert('RGBA'))
    solid = pixels[..., 3] > 127
    flat = Image.fromarray(pixels[..., :3][solid][None])
    small = flat.quantize(colours, kmeans=6, dither=Image.Dither.NONE).convert('RGB')
    out = np.zeros_like(pixels)
    out[solid] = np.dstack([np.asarray(small), np.full((1, solid.sum()), 255, np.uint8)])[0]

    return Image.fromarray(out)


def without_specks(picture, smallest=8):
    pixels = np.asarray(picture).copy()
    labels, count = labelled(pixels[..., 3] > 0)
    small = np.bincount(labels.ravel(), minlength=count + 1) < smallest
    small[0] = False
    pixels[small[labels]] = 0

    return Image.fromarray(pixels)


def filled(picture, from_row=0, widest=24):
    """Closes the holes lying between two solid pixels of a row, from `from_row` down."""
    pixels = np.asarray(picture).copy()
    for row in pixels[from_row:]:
        solid = np.flatnonzero(row[:, 3] > 0)
        for left, right in zip(solid, solid[1:]):
            if 1 < right - left <= widest:
                row[left + 1:right] = row[left]

    return Image.fromarray(pixels)


def lifted(picture, colour):
    """No black: every colour darker than `colour` comes half way up to it."""
    pixels = rgba(picture)
    floor = np.array(colour, float)
    low = pixels[..., :3] < floor
    pixels[..., :3] = np.where(low, (pixels[..., :3] + floor) / 2, pixels[..., :3])

    return picture_of(pixels)


def indexed(picture):
    """The same picture with its colours in a palette, a third of the bytes."""
    pixels = np.asarray(picture.convert('RGBA'))
    solid = pixels[..., 3] > 0
    colours, place = np.unique(pixels[solid][:, :3], axis=0, return_inverse=True)
    if len(colours) > 255:
        return picture

    out = np.zeros(solid.shape, np.uint8)
    out[solid] = place.ravel() + 1
    small = Image.fromarray(out, 'P')
    small.putpalette([0, 0, 0, *colours.ravel().tolist()])
    if not solid.all():
        small.info['transparency'] = 0

    return small
