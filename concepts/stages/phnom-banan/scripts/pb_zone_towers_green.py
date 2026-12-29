"""The fig's root and the leaves on the paving's face, off `chatgpt/laterite-gate`, taken from its
wall by their colour: roots pale and hardly red, leaves greener than they are red.
"""
import numpy as np
from PIL import Image

from pb_fit import folded
from pb_layers_cave_kit import mirrored, recoloured


def picked(source, box, keep):
    values = np.asarray(source.crop(box)).copy()
    colours = values[..., :3].astype(float)
    mine = keep(colours) & (values[..., 3] > 0)
    values[~mine] = 0

    return Image.fromarray(values, 'RGBA')


def is_root(colours):
    red, green, blue = colours[..., 0], colours[..., 1], colours[..., 2]

    return (green > red * 0.64) & (red > blue + 14) & (red > 66) & ~is_leaf(colours) & (blue > red * 0.34)


def is_leaf(colours):
    red, green, blue = colours[..., 0], colours[..., 1], colours[..., 2]

    return (green > red * 0.9) & (green > blue + 26)


def bark(colours):
    light = colours @ np.array([0.3, 0.59, 0.11])
    out = colours * (0.6, 0.62, 0.7) + (2, 8, 14)
    out[light > 200] = (0xda, 0xa8, 0x6c)

    return out


def sage(colours):
    light = colours @ np.array([0.3, 0.59, 0.11])
    out = colours * (0.5, 0.5, 0.62) + (4, 14, 20)
    out[light > 170] = (0xb4, 0xa2, 0x4c)

    return out


# the picture's own shade: a dark line down the right of what stands out from the wall
def shaded(picture, piece, x, y):
    values = np.asarray(piece).copy()
    values[values[..., 3] > 0] = (0x10, 0x1c, 0x26, 255)
    under = Image.fromarray(values, 'RGBA')
    clear = picture.copy()
    clear.alpha_composite(under, (x + 1, y + 1))
    held = np.asarray(clear).copy()
    held[np.asarray(picture)[..., 3] == 0] = 0
    out = Image.fromarray(held, 'RGBA')
    out.alpha_composite(piece, (x, y))

    return out


def rooted(picture, source, out):
    trunks = np.asarray(picked(source, (24, 72, 101, 187), is_root)).copy()
    # the frieze it grows over is of nearly its own colour: only its trunks come along
    trunks[:27, :35] = 0
    root = folded(recoloured(Image.fromarray(trunks, 'RGBA'), bark), 6)

    return shaded(picture, root, 306 + out, 8)


# box on the painting, x and row on the paving, turned round
LEAVES = [
    ((97, 59, 118, 89), 126, 14, False), ((262, 48, 302, 83), 228, 6, False), ((78, 118, 106, 147), 298, 32, False),
    ((338, 62, 353, 144), 104, 0, False), ((366, 64, 403, 108), -20, 0, True), ((97, 59, 118, 89), 352, 0, True),
    ((78, 118, 106, 147), 196, 40, True),
]


def hung(picture, source, out):
    for box, x, row, turned in LEAVES:
        leaf = folded(recoloured(picked(source, box, is_leaf), sage), 6)
        picture = shaded(picture, mirrored(leaf) if turned else leaf, x + out, row)

    return picture
