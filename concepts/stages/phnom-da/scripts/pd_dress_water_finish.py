"""What is done to a piece of pd_dress_water.py once it is cut: strays and backdrop colours off it, its
outline made whole again, its colours turned to its zone and counted."""
import numpy as np
from PIL import Image

from pd_art import grown, labelled, trimmed

LUMA = np.array([0.3, 0.59, 0.11])


def despeckled(picture, smallest=3):
    pixels = np.asarray(picture).copy()
    labels, count = labelled(pixels[..., 3] > 0)
    sizes = np.bincount(labels.ravel(), minlength=count + 1)
    pixels[np.isin(labels, np.nonzero(sizes < smallest)[0])] = 0

    return trimmed(Image.fromarray(pixels))


def few(picture, most=16):
    """At most `most` colours for what stands solid; shadows keep their softness."""
    pixels = np.asarray(picture).copy()
    solid = pixels[..., 3] == 255
    strip = Image.fromarray(pixels[solid][None, :, :3])
    pixels[solid, :3] = np.asarray(strip.quantize(most, Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert('RGB'))[0]

    return Image.fromarray(pixels)


def no_pink(picture):
    """What the backdrop left on an edge: a purple or crimson pixel takes its darkest channel."""
    pixels = np.asarray(picture).copy()
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))
    edge = grown(np.pad(pixels[..., 3] == 0, 1, constant_values=True), 1)[1:-1, 1:-1]
    pink = (pixels[..., 3] > 0) & (((red > green + 14) & (blue > green + 8)) | (edge & (red > green + 40) & (blue > green)))
    dark = pixels[..., :3].min(-1)
    pixels[pink, :3] = dark[pink][:, None]

    return Image.fromarray(pixels)


def brightness(pixels):
    return pixels[..., :3].astype(float) @ LUMA


def outlined(picture, colour=None, bare=98, but=None):
    """Lays the outline again where the smaller size lost it: outside every side of a pixel lighter
    than `bare`. Nothing goes under the foot, so the base stays where it stands. `but(pixels)` marks
    pixels that have no outline of their own (flames, straw ends, grass)."""
    pixels = np.pad(np.asarray(picture), ((1, 0), (1, 1), (0, 0)))
    solid = pixels[..., 3] > 0
    lit = solid & (brightness(pixels) > bare)
    if but is not None:
        lit &= ~but(pixels)

    ring = np.zeros(solid.shape, bool)
    for rows, columns in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        moved = np.roll(lit, (rows, columns), (0, 1))
        if rows == 1:
            moved[0] = False
        ring |= moved
    ring &= ~solid

    dark = pixels[solid][brightness(pixels[solid]).argmin(), :3] if colour is None else colour
    out = pixels.copy()
    out[ring, :3] = dark
    out[ring, 3] = 255

    return trimmed(Image.fromarray(out))


def is_flame(pixels):
    red, green, blue = (pixels[..., i].astype(int) for i in range(3))

    return (red > 200) & (green > 70) & (red - blue > 60)


def split_toned(picture, shadow, light, amount=0.3, saturation=1.0, only=None):
    """Turns a piece to its zone's air: dark pixels toward `shadow`, light ones toward `light`, each
    at the brightness it had. `only(pixels)` keeps it to some colours."""
    pixels = np.asarray(picture.convert('RGBA')).astype(float)
    rgb = pixels[..., :3]
    bright = (rgb @ LUMA)[..., None]
    share = np.clip(bright / 255, 0, 1)
    aim = np.array(shadow, float) * (1 - share) + np.array(light, float) * share
    aim = aim * bright / np.maximum((aim @ LUMA)[..., None], 1)
    mixed = bright + (rgb - bright) * saturation
    mixed += (aim - mixed) * amount
    if only is not None:
        mixed = np.where(only(pixels)[..., None], mixed, rgb)

    out = np.dstack([np.clip(mixed, 0, 255), pixels[..., 3]]).round().astype(np.uint8)
    out[out[..., 3] == 0] = 0

    return Image.fromarray(out)


def shade_under(picture, rows):
    """The deck's own shadow on the top of its posts."""
    pixels = np.asarray(picture).astype(float)
    for i, row in enumerate(rows):
        pixels[row, :, :3] *= 0.45 + 0.5 * i / len(rows)

    return Image.fromarray(pixels.round().astype(np.uint8))
