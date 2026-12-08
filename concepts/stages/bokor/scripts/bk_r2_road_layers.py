"""Round 2's recut of the Road's middle and far layers, written to art/r2/, which bk_layers.py
takes as they are:

- road-mid.png: the trees, the hut, the aqueduct and the pylon keyed from the painting
  `bk-road-mid` in ~/ComfyUI-Shared/output/bokor, each cut to its own outline above the grass line,
  hazed toward the road's fog, its foot thinning into the mist, and stood apart on one row,
- road-far.png: the export's mirrored far hill (art/r2/road-far-source.png) made no longer a mirror
  image, its right half wider and lower and meeting the left on one ridge line, both ends sloping
  down to nothing and its foot melting into the mist.

It also writes v-road-mid.png and v-road-far.png, each on a pale ground at 2x, to the folder it is
run from.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bk_r2_road_layers.py
"""
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

ART = Path(__file__).resolve().parents[1] / 'art/r2'
PAINTING = Path.home() / 'ComfyUI-Shared/output/bokor/bk-road-mid_00001_.png'
# the boxes below were measured on the painting at 1176 wide
SCALE = 1568 / 1176
GRASS_LINE = int(462 * SCALE)
PIECE_BOXES = {
    'trees': [(196, 468, 60, 470), (468, 545, 60, 352)],
    'aqueduct': [(468, 746, 355, 470)],
    'hut': [(772, 962, 272, 470)],
    'pylon': [(990, 1160, 60, 470), (905, 990, 60, 272)],
}
PLACES = (('trees', 40), ('hut', 226), ('aqueduct', 372), ('pylon', 610))
FOG = np.array([184, 200, 196])
FOOT_ROW = 188
END_SLOPE = 110


def box_mask(shape, boxes):
    mask = np.zeros(shape, bool)
    for left, right, top, bottom in boxes:
        mask[int(top * SCALE):int(bottom * SCALE), int(left * SCALE):int(right * SCALE)] = True

    return mask


def large_parts(mask, least=1500):
    labels, count = ndimage.label(mask)
    sizes = ndimage.sum(mask, labels, range(1, count + 1))

    return np.isin(labels, [i + 1 for i, size in enumerate(sizes) if size > least])


def misted(piece):
    values = piece.copy()
    values[..., :3] = (values[..., :3] * 0.7 + FOG * 0.3).astype('uint8')
    # a soft ramp rather than a dither, so no dotted line shows over the sea
    height = values.shape[0]
    for k, alpha in enumerate((40, 90, 140, 190, 230)):
        row = height - 1 - k
        values[row, :, 3] = (values[row, :, 3].astype(int) * alpha // 255).astype('uint8')

    return values


def piece(painting, solid, name):
    mask = box_mask(solid.shape, PIECE_BOXES[name]) & solid
    mask[GRASS_LINE:] = False
    # eroded past the key's fringe
    mask = ndimage.binary_erosion(large_parts(mask), iterations=2)

    rows, columns = np.where(mask)
    top, bottom, left, right = rows.min(), rows.max() + 1, columns.min(), columns.max() + 1
    alpha = (mask[top:bottom, left:right] * 255).astype('uint8')
    cut = np.dstack([painting[top:bottom, left:right].astype('uint8'), alpha])
    image = Image.fromarray(cut, 'RGBA')
    image = image.resize((round(image.width * 0.225), round(image.height * 0.225)), Image.NEAREST)
    values = misted(np.asarray(image))
    print(name, values.shape)

    return Image.fromarray(values, 'RGBA')


def road_mid():
    painting = np.asarray(Image.open(PAINTING).convert('RGB')).astype(int)
    red, green, blue = painting[..., 0], painting[..., 1], painting[..., 2]
    solid = ~((red > 140) & (blue > 110) & (green < 125) & (red - green > 55) & (blue - green > 35))
    pieces = {name: piece(painting, solid, name) for name in PIECE_BOXES}

    layer = Image.new('RGBA', (760, 216), (0, 0, 0, 0))
    for name, x in PLACES:
        layer.alpha_composite(pieces[name], (x, FOOT_ROW - pieces[name].height))

    colours = layer.convert('RGB').quantize(
        48, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert('RGB')

    return Image.fromarray(np.dstack([np.asarray(colours), np.asarray(layer)[..., 3]]), 'RGBA')


def unmirrored(source):
    width, height = source.size
    half = width // 2
    rows = np.where((np.asarray(source)[..., 3] > 0).any(1))[0]
    top, foot = rows.min(), rows.max()

    right = source.crop((half, 0, width, height)).crop((0, top, width - half, foot + 1))
    right = right.resize((int(right.width * 1.28), int(right.height * 0.84)), Image.NEAREST)
    canvas = Image.new('RGBA', (half + right.width, height), (0, 0, 0, 0))
    canvas.alpha_composite(source.crop((0, 0, half, height)), (0, 0))
    canvas.alpha_composite(right, (half, foot + 1 - right.height))

    return np.asarray(canvas).copy(), half, top, foot


def first_solid_row(values, x, foot):
    rows = np.where(values[:, x, 3] > 0)[0]

    return rows.min() if len(rows) else foot


def meet_on_one_ridge(values, half, foot, rng):
    # the taller left half comes down to the right half's height over 60 columns
    right_top = int(np.median([first_solid_row(values, x, foot) for x in range(half + 2, half + 12)]))
    for x in range(half - 60, half):
        share = (x - (half - 60)) / 60
        left_top = first_solid_row(values, x, foot)
        cut = left_top + (right_top - left_top) * (share ** 1.3) + rng.randint(-1, 2) + 1.5 * np.sin(x * 0.8)
        values[:max(0, int(cut)), x, 3] = 0


def slope_ends(values, top, foot, rng):
    width = values.shape[1]
    for x in range(width):
        from_end = min(x, width - 1 - x)
        if from_end >= END_SLOPE:
            continue

        share = from_end / END_SLOPE
        cut = foot - (foot - top) * (share ** 0.8) + rng.randint(-2, 3) + 2 * np.sin(x * 0.9)
        values[:max(0, int(cut)), x, 3] = 0
        if from_end < 24:
            values[:, x, 3] = (values[:, x, 3].astype(int) * (from_end + 0.5) / 24).astype('uint8')


def melt_foot(values, foot):
    for k in range(16):
        values[foot - k, :, 3] = (values[foot - k, :, 3].astype(int) * (k + 0.5) / 16).astype('uint8')


def road_far(source):
    values, half, top, foot = unmirrored(source)
    rng = np.random.RandomState(3)
    meet_on_one_ridge(values, half, foot, rng)
    slope_ends(values, top, foot, rng)
    melt_foot(values, foot)
    print('road-far', values.shape)

    return Image.fromarray(values, 'RGBA')


def preview(layer, name):
    ground = Image.new('RGBA', layer.size, (150, 170, 172, 255))
    ground.alpha_composite(layer)
    shown = ground.convert('RGB').crop((0, 50, layer.width, 216))
    shown.resize((layer.width * 2, 332), Image.NEAREST).save(f'v-{name}')


def main():
    mid = road_mid()
    mid.save(ART / 'road-mid.png')
    far = road_far(Image.open(ART / 'road-far-source.png').convert('RGBA'))
    far.save(ART / 'road-far.png')

    preview(mid, 'road-mid.png')
    preview(far, 'road-far.png')


if __name__ == '__main__':
    main()
