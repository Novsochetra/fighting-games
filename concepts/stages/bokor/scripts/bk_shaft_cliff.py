"""The cable ride's tall cliff, art/shaft-cliff-tall.png, and the part of it hung under the Heath,
art/heath-skirt-cliff.png (the same cliff without its top 66 rows), keyed from the painting
`bk-shaft-cliff` in ~/ComfyUI-Shared/output/bokor: the sky on its open left side cut away, specks
and thin wisps cleared, a dark outline down the open side, its lower stretch repeated a little
darker under it, 48 colours, and its foot dithered away. It also writes v-cliff.png, the cliff on a
pale ground at 2x, to the folder it is run from.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bk_shaft_cliff.py
"""
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

ART = Path(__file__).resolve().parents[1] / 'art'
PAINTING = Path.home() / 'ComfyUI-Shared/output/bokor/bk-shaft-cliff_00001_.png'
WIDTH, HEIGHT = 230, 410
OUTLINE = (22, 39, 46)
BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16
SMALLEST_PART = 2500
REPEAT_FROM = 250
JOIN_ROWS = 16
FOOT_ROWS = 40


def sky(values):
    red, green, blue = values[..., 0], values[..., 1], values[..., 2]
    brightness = red + green + blue
    air = ((blue - red >= 14) & (brightness >= 250) & (green <= blue + 6)) | (brightness > 560)
    air[:, WIDTH:] = False
    # the far left is hazier, so a duller blue still reads as sky there
    near = np.zeros_like(air)
    near[:, :150] = True
    air |= near & (blue - red >= 8) & (brightness >= 185) & (green <= blue + 12)
    air = ndimage.binary_opening(air, structure=np.ones((3, 3), bool))

    # only sky that reaches the left or top edge, never a pale patch inside the rock
    labels, _ = ndimage.label(air)
    edge = set(np.unique(labels[:, 0])) | set(np.unique(labels[0, :WIDTH]))
    edge.discard(0)
    air = np.isin(labels, list(edge))
    air = ndimage.binary_closing(air, structure=np.ones((5, 5), bool))

    return ndimage.binary_fill_holes(air)


def keyed(painting):
    values = np.asarray(painting).astype(int)
    alpha = (~sky(values)).astype('uint8') * 255
    full = Image.fromarray(np.dstack([values.astype('uint8'), alpha]), 'RGBA')

    return np.asarray(full.resize((WIDTH, HEIGHT), Image.NEAREST)).copy()


def drop_small_parts(sprite):
    solid = sprite[..., 3] > 0
    labels, count = ndimage.label(solid)
    sizes = ndimage.sum(solid, labels, range(1, count + 1))
    kept = np.isin(labels, [i + 1 for i, size in enumerate(sizes) if size > SMALLEST_PART])
    sprite[~kept, 3] = 0


def drop_thin_wisps(sprite):
    solid = sprite[..., 3] > 0
    thin = solid & ~ndimage.binary_opening(solid, structure=np.ones((5, 5), bool))
    thin[:, 60:] = False
    sprite[thin, 3] = 0


def outline_open_side(sprite):
    solid = sprite[..., 3] > 0
    rim = solid & ~ndimage.binary_erosion(solid, structure=np.ones((3, 3), bool))
    rim[:, 120:] = False
    rim[0] = False
    rim[-1] = False
    rim[:, :1] = False
    sprite[rim, :3] = OUTLINE


def lengthened(sprite):
    lower = sprite[REPEAT_FROM:].copy().astype(float)
    lower[..., :3] = lower[..., :3] * 0.88 + np.array(OUTLINE) * 0.12
    lower = lower.astype('uint8')

    height = HEIGHT + lower.shape[0] - JOIN_ROWS
    out = np.zeros((height, WIDTH, 4), 'uint8')
    out[:HEIGHT] = sprite

    # the repeat comes in over its first rows through an ordered dither counted from its own top
    rows = np.arange(JOIN_ROWS)[:, None]
    threshold = BAYER[rows % 4, np.arange(WIDTH)[None, :] % 4]
    joined = threshold < (rows + 0.5) / JOIN_ROWS
    join = out[HEIGHT - JOIN_ROWS:HEIGHT]
    join[joined] = lower[:JOIN_ROWS][joined]
    out[HEIGHT:] = lower[JOIN_ROWS:]

    return out


def quantized(sprite):
    colours = Image.fromarray(sprite[..., :3], 'RGB').quantize(
        48, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert('RGB')

    return np.dstack([np.asarray(colours), sprite[..., 3]])


def dissolve_foot(sprite):
    height = sprite.shape[0]
    rows = np.arange(height - FOOT_ROWS, height)[:, None]
    threshold = BAYER[rows % 4, np.arange(WIDTH)[None, :] % 4]
    gone = threshold < (np.arange(FOOT_ROWS)[:, None] + 0.5) / FOOT_ROWS
    sprite[height - FOOT_ROWS:, :, 3][gone] = 0


def preview(sprite):
    height = sprite.shape[0]
    ground = Image.new('RGBA', (WIDTH, height), (170, 190, 195, 255))
    ground.alpha_composite(Image.fromarray(sprite, 'RGBA'))
    ground.convert('RGB').resize((WIDTH * 2, height * 2), Image.NEAREST).save('v-cliff.png')


def main():
    sprite = keyed(Image.open(PAINTING).convert('RGB'))
    drop_small_parts(sprite)
    drop_thin_wisps(sprite)
    drop_small_parts(sprite)
    outline_open_side(sprite)

    cliff = quantized(lengthened(sprite))
    dissolve_foot(cliff)

    Image.fromarray(cliff, 'RGBA').save(ART / 'shaft-cliff-tall.png')
    print(cliff.shape)
    Image.fromarray(cliff[66:], 'RGBA').save(ART / 'heath-skirt-cliff.png')
    print(cliff[66:].shape)
    preview(cliff)


if __name__ == '__main__':
    main()
