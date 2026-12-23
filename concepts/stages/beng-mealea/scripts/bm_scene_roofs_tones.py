"""The Gallery Roofs' planes by tone. Each picture is laid by how light it is onto a ramp of its plane:
the nearer, the deeper its blue shade and the stronger its gold; the farther, the more both go into the
haze over the trees."""
from pathlib import Path

import numpy as np
from PIL import Image

from bm_kit_matter import ramp

# the set pieces painted for this mission
CHATGPT = Path(__file__).resolve().parents[1] / 'chatgpt'
WEIGHTS = np.array([0.3, 0.59, 0.11])

# leaves from the far haze to the crowns beside the roofs, dark to light
HAZE_LEAF = ramp('#7fa6a0', '#94b09c', '#afbb97', '#cbc48f', '#e3cb88', '#f3d587')
FAR_LEAF = ramp('#5a8f9a', '#66989b', '#77a297', '#8eab90', '#abb486', '#cbbd7b', '#e8c878')
MID_LEAF = ramp('#33677a', '#41767c', '#538578', '#6d936f', '#919f64', '#b9aa5c', '#dfba5d', '#f7d47a')
NEAR_LEAF = ramp('#1f4759', '#285763', '#356662', '#4a7558', '#6b814c', '#968d43', '#c99f45', '#efc45c')
CROWN_LEAF = ramp('#17364a', '#1d4553', '#265353', '#386149', '#5a6e3e', '#8d7f36', '#c79c3b', '#f3c853', '#fee493')

FAR_WOOD = ramp('#5d8a92', '#86a095', '#b7b68b', '#e0c883', '#f7dc96')
MID_WOOD = ramp('#37607a', '#5a7c86', '#8d937f', '#c4a971', '#ebc87c', '#ffe6a4')
NEAR_WOOD = ramp('#24455e', '#3f6685', '#6f7a78', '#a38c66', '#d3ab68', '#f3cf82', '#fff0bf')

# the great heap against the brightest of the sky: one cool mass with a gold edge
HEAP_STONE = ramp('#356882', '#467a8c', '#5b8a8e', '#7f9a85', '#b9ab76', '#ebc773', '#ffe49b')
HEAP_LEAF = ramp('#2f6076', '#3d707b', '#527f77', '#77906a', '#a89f5c', '#d8b45c', '#f6d073')
MID_STONE = ramp('#2f5a76', '#44708a', '#64828a', '#948f74', '#c6a765', '#ecc56e', '#fee3a0')


def lightness(pixels):
    return pixels[..., :3].astype(float) @ WEIGHTS


def toned(image, tones, low=None, high=None, gamma=1.0):
    """Every solid pixel by how light it is, between the darkest and the lightest of the picture (or
    `low` and `high`), as one step of the ramp: flat clusters, nothing blended."""
    pixels = np.asarray(image.convert('RGBA'))
    solid = pixels[..., 3] > 0
    light = lightness(pixels)
    low = np.percentile(light[solid], 4) if low is None else low
    high = np.percentile(light[solid], 97) if high is None else high
    share = np.clip((light - low) / max(high - low, 1), 0, 1) ** gamma
    out = np.zeros_like(pixels)
    out[solid, :3] = tones[(share * (len(tones) - 1)).round().astype(int)][solid]
    out[solid, 3] = 255

    return Image.fromarray(out)


def rounded(image, tones, form=0.55, gamma=1.0):
    """A crown laid by its own leaves and by its round form together: lit at its upper left, in its own
    shade at its foot and on its right, so a row of them reads as crowns and not as leaves."""
    pixels = np.asarray(image.convert('RGBA'))
    solid = pixels[..., 3] > 0
    light = lightness(pixels)
    low, high = np.percentile(light[solid], [4, 97])
    y, x = np.mgrid[0:image.height, 0:image.width]
    across, down = 2 * x / image.width - 1, 2 * y / image.height - 1
    shape = np.clip(0.52 - across * 0.32 - down * 0.52, 0, 1)
    share = np.clip((light - low) / max(high - low, 1), 0, 1) * (1 - form) + shape * form
    out = np.zeros_like(pixels)
    out[solid, :3] = tones[(share ** gamma * (len(tones) - 1)).round().astype(int)][solid]
    out[solid, 3] = 255

    return Image.fromarray(out)


def flipped(image):
    return image.transpose(Image.Transpose.FLIP_LEFT_RIGHT)


def bark_of(pixels):
    """Where a painted tree shows its pale trunk and boughs: little colour, some light."""
    rgb = pixels[..., :3].astype(int)
    red, green, blue = np.moveaxis(rgb, -1, 0)

    return (rgb.max(-1) - rgb.min(-1) < 58) & (lightness(pixels) > 70) & ~(green > red + 12)


def tree(image, leaf, wood, trunk_from=0.0, **look):
    """A tree in two ramps: its leaves in one, its trunk (what is pale under `trunk_from` of its height)
    in the other."""
    pixels = np.asarray(image.convert('RGBA'))
    rows = np.arange(pixels.shape[0])[:, None] >= pixels.shape[0] * trunk_from
    trunk = bark_of(pixels) & rows & (pixels[..., 3] > 0)
    leaves = np.asarray(toned(image, leaf, **look)).copy()
    leaves[trunk] = np.asarray(toned(image, wood, 60, 225))[trunk]

    return Image.fromarray(leaves)


def lit_edge(image, colour, side=-1, rows=None):
    """The low sun's own rim: the pixels whose neighbour on the left is open air."""
    pixels = np.asarray(image.convert('RGBA')).copy()
    solid = pixels[..., 3] > 0
    beside = np.roll(np.pad(solid, 1), -side, 1)[1:-1, 1:-1]
    lit = solid & ~beside
    if rows:
        lit[rows:] = False

    pixels[lit, :3] = colour

    return Image.fromarray(pixels)
