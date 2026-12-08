"""The cellars' long back wall, art/back-cellar-long.png, built from two paintings in
~/ComfyUI-Shared/output/bokor: the three vaulted bays of `bk-cellar-back`, each fitted to 410 wide
and repeated as seven (one turned round, one with the boiler and one with the range and its copper
pots keyed out of `bk-cellar-near` stood in it, one with its oven swapped for shelves), then calmed
toward the cellar's teal with the flames kept bright, darkened toward the lift's shaft at the right,
cut to 216 rows high and 48 colours. It prints its size and also writes cellar-long-full.png (the
wall at the paintings' size) and v-cellar-long.png (at 2x) to the folder it is run from.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bk_back_cellar_long.py
"""
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

ART = Path(__file__).resolve().parents[1] / 'art'
PAINTINGS = Path.home() / 'ComfyUI-Shared/output/bokor'
BAY_EDGES = [170, 580, 990, 1395]
BAY_WIDTH = 410
FLOOR = 514
TEAL = np.array([63, 91, 95.])
SHADOW = np.array([22, 39, 46])
FLAME = np.array([250, 214, 140])


def painting(name):
    return Image.open(PAINTINGS / f'{name}_00001_.png').convert('RGB')


def cleaned(back):
    dark = back.sum(2) < 110
    # small pale patches where the wall is mostly dark are blacked out with it
    mostly_dark = ndimage.uniform_filter(dark.astype(float), size=31) > 0.62
    specks = (~dark) & mostly_dark
    labels, count = ndimage.label(specks)
    sizes = ndimage.sum(specks, labels, range(1, count + 1))
    small = np.isin(labels, [i + 1 for i, size in enumerate(sizes) if size < 260])

    base = back.copy()
    base[small] = (20, 34, 40)
    base[dark] = base[dark] * 0.4 + np.array([16, 28, 34])
    flame = (back[..., 0] > 215) & (back[..., 1] > 150) & (back[..., 2] < 170) & ~small

    return base, flame


def fitted(values):
    image = Image.fromarray(values.clip(0, 255).astype('uint8')).resize((BAY_WIDTH, values.shape[0]), Image.NEAREST)

    return np.asarray(image).astype(float)


def fitted_mask(mask):
    image = Image.fromarray((mask * 255).astype('uint8')).resize((BAY_WIDTH, mask.shape[0]), Image.NEAREST)

    return np.asarray(image) > 127


def bays(base, flame):
    edges = list(zip(BAY_EDGES, BAY_EDGES[1:]))

    return ([fitted(base[:, left:right]) for left, right in edges],
            [fitted_mask(flame[:, left:right]) for left, right in edges])


def shelves_bay(oven_bay):
    shelves = oven_bay.copy()
    shelves[:, 62:207] = shelves[:, 215:360].copy()[:, ::-1]

    return shelves


def keyed_prop(near, key, box, scale):
    left, right, top, bottom = box
    alpha = ndimage.binary_erosion(~key[top:bottom, left:right], iterations=1)
    values = np.dstack([near[top:bottom, left:right].astype('uint8'), (alpha * 255).astype('uint8')])
    image = Image.fromarray(values, 'RGBA')

    return image.resize((round(image.width * scale), round(image.height * scale)), Image.NEAREST)


def props():
    near = np.asarray(painting('bk-cellar-near')).astype(int)
    red, green, blue = near[..., 0], near[..., 1], near[..., 2]
    key = (red > 140) & (blue > 90) & (green < 125) & (red - green > 55) & (blue - green > 25)

    return keyed_prop(near, key, (198, 438, 57, 626), 0.50), keyed_prop(near, key, (439, 801, 217, 626), 0.50)


def stood_in(bay, prop, centre):
    image = Image.fromarray(bay.clip(0, 255).astype('uint8')).convert('RGBA')
    image.alpha_composite(prop, (int(centre - prop.width / 2), int(FLOOR - prop.height)))

    return np.asarray(image.convert('RGB')).astype(float)


def joined(bay_values, bay_flames):
    left, oven, arch = bay_values
    left_flame, oven_flame, arch_flame = bay_flames
    boiler, cooking_range = props()
    run = [
        (left[:, ::-1], left_flame[:, ::-1]),
        (left, left_flame),
        (stood_in(oven, boiler, 290), oven_flame),
        (arch, arch_flame),
        (stood_in(arch, cooking_range, 205), arch_flame),
        (shelves_bay(oven), oven_flame),
        (arch, arch_flame),
    ]

    wall = np.concatenate([values for values, _ in run], 1)[:, 56:]
    flames = np.concatenate([flame for _, flame in run], 1)[:, 56:]

    return wall, flames


def calmed(wall, flame):
    calm = wall * 0.62 + TEAL * 0.38
    calm[..., 0] *= 0.94
    calm[..., 2] *= 1.03
    calm[flame] = FLAME
    calm[560:] = wall[560:] * 0.8 + TEAL * 0.2

    # the last bay is the lift's shaft, which falls darker
    width = calm.shape[1]
    ramp = np.clip((np.arange(width) - (width - 470)) / 120, 0, 1)[None, :, None] * 0.22

    return calm * (1 - ramp) + SHADOW * ramp


def main():
    back = np.asarray(painting('bk-cellar-back')).astype(float)
    wall, flame = joined(*bays(*cleaned(back)))

    full = Image.fromarray(calmed(wall, flame).clip(0, 255).astype('uint8'))
    full.save('cellar-long-full.png')

    small = full.resize((round(full.width * 0.3214), 216), Image.NEAREST).quantize(
        48, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert('RGB')
    small.save(ART / 'back-cellar-long.png')
    print(small.size)
    small.resize((small.width * 2, 432), Image.NEAREST).save('v-cellar-long.png')


if __name__ == '__main__':
    main()
