"""The skies of the Dry Baray, the Causeway and the Moat: flat tones round the place where code draws the
sun, met in level strokes, and clouds cut from the painted skies and set by hand.
"""
import numpy as np
from PIL import Image

from bc_art import painting
from bc_fit import shrunk
from bc_layers_kit import ramp, relit, solid, stand, strokes, toned

# where code draws the sun on the screen, and how much brighter its air is
SUN = (118, 68)


def air(width, horizon, look):
    """Row by row from the high colour to the horizon's, brighter round the sun at column `sun`."""
    rows, columns = np.mgrid[:horizon, :width]
    away = np.hypot(columns - look['sun'], (rows - SUN[1]) * 1.25)
    glow = np.clip(1 - away / look['reach'], 0, 1) ** 1.4 * look['glow']
    field = (rows / horizon) ** look.get('bend', 1.0) * (1 - look.get('rest', 0.0)) + glow
    count = look['count']
    # the noise is under one tone, so only the edge between two tones breaks up
    field += (strokes(field.shape, look['seed'], 6, 26) - 0.5) * 0.7 / count

    return toned(np.clip(field, 0, 0.999), ramp(look['stops'], count))


def cloud_mask(pixels, step):
    """What is not sky: the sky is all that can be reached from the picture's top and sides in small
    steps of colour, so a cloud's own shade stays its own."""
    height, width = pixels.shape[:2]
    sky = np.zeros((height, width), bool)
    ways = [(0, column) for column in range(width)]
    while ways:
        row, column = ways.pop()
        if sky[row, column]:
            continue

        sky[row, column] = True
        for down, along in ((row + 1, column), (row - 1, column), (row, column + 1), (row, column - 1)):
            inside = 0 <= down < height and 0 <= along < width
            if inside and not sky[down, along] and np.abs(pixels[down, along] - pixels[row, column]).max() <= step:
                ways.append((down, along))

    return ~sky


def cloud(name, box, step, width=None):
    """One cloud of a painted sky, `box` in the game pixels of its 504 wide picture."""
    crop = painting(name, 504, keyed=False).crop(box)
    pixels = np.asarray(crop.convert('RGB')).astype(int)
    out = np.dstack([pixels, np.where(cloud_mask(pixels, step), 255, 0)]).astype(np.uint8)
    out[out[..., 3] == 0] = 0
    piece = Image.fromarray(out)
    piece = piece.crop(piece.getchannel('A').getbbox())

    return shrunk(piece, width=width) if width and width < piece.width else piece


def clouded(plate, horizon, clouds):
    """`clouds` are (picture, column, row of its foot, its ramp of tones)."""
    canvas = solid(plate)
    for piece, x, foot, stops in clouds:
        stand(canvas, relit(piece, stops, 7) if stops else piece, x, min(foot, horizon - 1))

    return canvas
