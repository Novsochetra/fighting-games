"""Cutting tools for the Banteay Srei paintings (mission 20).

Krea painted every keyed sheet on its own magenta, from (186, 46, 186) to (226, 103, 198), so the
key is read off each sheet's border instead of one fixed colour. The rose stone sits next to that
key on the colour wheel, so after the cut three guards run on every piece:

- the edge ring loses what is still magenta, and what is left of the pink in it turns warm,
- nothing opaque stays purple: violet and magenta hues fold to rose-red (warm side) or to deep
  teal (cool side), as the plan's light asks ("no pink, no purple"),
- bright emerald leaves fold to olive and gold-green (the hero's green is his alone).

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 <script>
"""
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

PAINTINGS = Path.home() / 'ComfyUI-Shared/output/banteay-srei'
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
GAME = ROOT / 'apps/web/games/steel-and-dust'
OUT = GAME / 'assets/backdrops/banteay-srei'


def array(image):
    return np.asarray(image, dtype=np.float64)


def picture(values, mode='RGBA'):
    return Image.fromarray(np.clip(np.rint(values), 0, 255).astype(np.uint8), mode)


def painting(name):
    return Image.open(PAINTINGS / f'{name}_00001_.png').convert('RGB')


def magenta(rgb):
    red, green, blue = rgb[..., 0], rgb[..., 1], rgb[..., 2]

    return (red - green > 70) & (blue - green > 45) & (blue > 0.38 * red)


def border_keys(rgb):
    # a sheet's magenta drifts from top to bottom, so each side and each band of rows gives a key
    strips = [rgb[:6], rgb[-6:]] + [rgb[top:top + rgb.shape[0] // 4, side] for top in range(0, rgb.shape[0], rgb.shape[0] // 4) for side in (slice(0, 6), slice(-6, None))]
    keys = []
    for strip in strips:
        flat = strip.reshape(-1, 3)
        pink = flat[magenta(flat)]
        if len(pink) > 20:
            keys.append(np.median(pink, axis=0))

    return keys


def key_share(rgb, key, reach=95):
    # how much of a pixel is the key: near the sheet's own magenta in colour, and magenta in hue
    distance = np.sqrt(((rgb - key) ** 2).sum(axis=2))
    near = np.clip((reach - distance) / 50, 0, 1)
    hue = magenta(rgb)

    return np.where(hue, np.maximum(near, np.clip((70 - distance) / 70, 0, 1)), near * 0.5)


def unkey(rgb, keys, reach=95):
    if not keys:
        return np.dstack([rgb, np.full(rgb.shape[:2], 255.0)])

    shares = np.stack([key_share(rgb, key, reach) for key in keys])
    nearest = shares.argmax(axis=0)
    share = shares.max(axis=0)
    key = np.array(keys)[nearest]
    paint_share = np.maximum(1 - share, 1e-6)[..., None]
    paint = np.clip((rgb - share[..., None] * key) / paint_share, 0, 255)
    alpha = np.where(share > 0.5, 0, 255)
    values = np.dstack([paint, alpha])
    values[alpha == 0] = 0

    return values


def ring(solid):
    return solid & ~ndimage.binary_erosion(solid, structure=np.ones((3, 3)))


def defringed(values, passes=3):
    for _ in range(passes):
        edge = ring(values[..., 3] > 0)
        values[edge & magenta(values[..., :3])] = 0

    edge = ring(values[..., 3] > 0)
    red, green, blue = values[..., 0], values[..., 1], values[..., 2]
    spill = edge & (blue > green + 20) & (red > green + 20)
    values[spill, 2] = np.minimum(blue[spill], green[spill] + 0.35 * (blue[spill] - green[spill]))

    return values


def rgb_hsv(flat):
    maximum, minimum = flat.max(1), flat.min(1)
    delta = maximum - minimum
    safe = np.where(delta == 0, 1, delta)
    red, green, blue = flat[:, 0], flat[:, 1], flat[:, 2]
    hue = np.where(maximum == red, ((green - blue) / safe) % 6, np.where(maximum == green, (blue - red) / safe + 2, (red - green) / safe + 4)) / 6
    hue = np.where(delta == 0, 0, hue)
    sat = np.where(maximum == 0, 0, delta / np.where(maximum == 0, 1, maximum))

    return np.stack([hue, sat, maximum], 1)


def hsv_rgb(hsv):
    hue, sat, val = hsv[:, 0] * 6, hsv[:, 1], hsv[:, 2]
    i = np.floor(hue).astype(int) % 6
    f = hue - np.floor(hue)
    p, q, t = val * (1 - sat), val * (1 - sat * f), val * (1 - sat * (1 - f))
    table = [(val, t, p), (q, val, p), (p, val, t), (p, q, val), (t, p, val), (val, p, q)]
    out = np.zeros((len(hue), 3))
    for k, (r, g, b) in enumerate(table):
        mask = i == k
        out[mask] = np.stack([r[mask], g[mask], b[mask]], 1)

    return out


def unpurpled(values, warm_hue=0.985, cool_hue=0.54):
    # violet and magenta hues (about 260 to 345 degrees) fold away from purple: the redder half to
    # rose-red, the bluer half to deep teal
    shape = values[..., :3].shape
    hsv = rgb_hsv(values[..., :3].reshape(-1, 3) / 255)
    hue, sat, val = hsv[:, 0], hsv[:, 1], hsv[:, 2]
    purple = (hue > 0.72) & (hue < 0.96) & (sat > 0.1) & (values[..., 3].reshape(-1) > 0)
    target = np.where(hue > 0.84, warm_hue, cool_hue)
    sat = np.where(purple & (target == cool_hue), sat * 0.75, sat)
    hue = np.where(purple, target, hue)
    values[..., :3] = (hsv_rgb(np.stack([hue, sat, val], 1)) * 255).reshape(shape)

    return values


def olive_leaves(values):
    red, green, blue = values[..., 0], values[..., 1], values[..., 2]
    emerald = (green > red + 25) & (green > blue + 10) & (values[..., 3] > 0)
    light = (red + green + blue) / 3
    values[emerald, 0] = light[emerald] * 0.95 + 18
    values[emerald, 1] = light[emerald] * 1.08 + 14
    values[emerald, 2] = light[emerald] * 0.55

    return values


def keyed(name, box=None, leaves=True, reach=95):
    rgb = array(painting(name))
    keys = border_keys(rgb)
    if box:
        rgb = rgb[box[1]:box[3], box[0]:box[2]]

    values = unpurpled(defringed(unkey(rgb, keys, reach)))

    return picture(olive_leaves(values) if leaves else values)


def guard(image):
    # run on anything scaled or tinted after the cut, so no step brings purple back
    return picture(unpurpled(array(image.convert('RGBA'))))


def hard(image, threshold=128):
    values = array(image)
    solid = values[..., 3] >= threshold
    values[..., 3] = np.where(solid, 255, 0)
    values[~solid] = 0

    return picture(values)


def resized(image, scale=None, size=None):
    size = size or (max(1, round(image.width * scale)), max(1, round(image.height * scale)))
    small = image.convert('RGBa').resize(size, Image.Resampling.LANCZOS).convert('RGBA')

    return hard(small)


def trimmed(image):
    box = image.getbbox()

    return image.crop(box) if box else image


def despeckled(image, smallest=6):
    values = np.asarray(image).copy()
    labels, count = ndimage.label(values[..., 3] > 0, structure=np.ones((3, 3)))
    if count == 0:
        return image

    sizes = ndimage.sum(labels > 0, labels, range(1, count + 1))
    small = np.isin(labels, [i + 1 for i, size in enumerate(sizes) if size < smallest])
    values[small] = 0

    return Image.fromarray(values, 'RGBA')


def pieces(image, join=6, share=0.004):
    # every piece of a keyed sheet, as (box, image), rows top to bottom, each left to right
    values = np.asarray(image)
    solid = values[..., 3] > 0
    grown = ndimage.binary_dilation(solid, iterations=join) if join else solid
    labels, count = ndimage.label(grown, structure=np.ones((3, 3)))
    labels = np.where(solid, labels, 0)
    sizes = ndimage.sum(solid, labels, range(1, count + 1))
    found = []
    for label in [i + 1 for i, size in enumerate(sizes) if size >= share * sizes.max()]:
        ys, xs = np.nonzero(labels == label)
        box = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)
        piece = values.copy()
        piece[labels != label] = 0
        found.append((box, Image.fromarray(piece, 'RGBA').crop(box)))

    return ordered(found)


def ordered(found):
    rows = []
    for item in sorted(found, key=lambda item: item[0][1]):
        box = item[0]
        if rows and box[1] < rows[-1][0] - 0.3 * (box[3] - box[1]):
            rows[-1][1].append(item)
            rows[-1][0] = max(rows[-1][0], box[3])
        else:
            rows.append([box[3], [item]])

    return [item for _, row in rows for item in sorted(row, key=lambda item: item[0][0])]


def save(image, relative):
    path = OUT / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    image.save(path, optimize=True)

    return image


def on(image, colour=(32, 52, 58)):
    # a cut laid on a flat colour, to look at its edges
    back = Image.new('RGBA', image.size, colour + (255,))
    back.alpha_composite(image.convert('RGBA'))

    return back.convert('RGB')


def filled_holes(image, deep=(58, 30, 26), mouth=(110, 58, 40), smallest=40):
    # a doorway or window Krea left open to the key is warm shadowed stone, not a hole to the sky:
    # dark at its back, warmer toward its mouth (the bottom, where the floor light reaches)
    values = array(image)
    clear = values[..., 3] == 0
    labels, count = ndimage.label(clear)
    edge = set(np.unique(np.concatenate([labels[0], labels[-1], labels[:, 0], labels[:, -1]])))
    for label in range(1, count + 1):
        if label in edge:
            continue

        ys, xs = np.nonzero(labels == label)
        if len(ys) < smallest:
            continue

        share = ((ys - ys.min()) / max(1, ys.max() - ys.min())) ** 2
        values[ys, xs, :3] = np.array(deep) * (1 - share[:, None]) + np.array(mouth) * share[:, None]
        values[ys, xs, 3] = 255

    return picture(values)
