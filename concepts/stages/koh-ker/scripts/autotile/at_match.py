"""A kit's stone moved onto the stone of the painting it stands in front of, its joints lifted a
step off its outline, and its plain blocks cleaned of glints and stains.

- `matched`: every stone pixel takes the painting's colour at the same rank of lightness (the kit
  keeps its own light and texture, the painting gives the colours), grass left as it is;
- `shifted`: hue, saturation and value moved by hand (the laterite toward the Red Gate's red);
- `lifted`: the joints inside a block one step lighter than the block's outline, so the outline
  stands out from the grid;
- `plained`: a stone's glint, crack and stain pixels replaced by its own plain colour.
"""
import colorsys

import numpy as np
from PIL import Image

BINS = 48


def greenish(rgb):
    # grass and moss, the yellow-green blade tips too, which a stone's colour moves must not touch
    red, green, blue = rgb[..., 0], rgb[..., 1], rgb[..., 2]

    return ((green > red * 1.02) & (green > blue * 1.08)) | ((green >= red * 0.93) & (green > blue * 1.3))


def each(parts, change):
    return {name: [change(cell) for cell in found] if isinstance(found, list) else change(found)
            for name, found in parts.items()}


def stone_pixels(parts):
    cells = [cell for found in parts.values() for cell in (found if isinstance(found, list) else [found])]
    pixels = np.concatenate([cell.reshape(-1, 4) for cell in cells]).astype(np.float64)
    solid = pixels[pixels[:, 3] > 0][:, :3]

    return solid[~greenish(solid)]


def lightness(rgb):
    return rgb @ np.array([0.3, 0.55, 0.15])


def ramp_of(path, keep):
    pixels = np.asarray(Image.open(path).convert('RGBA')).reshape(-1, 4).astype(np.float64)
    pixels = pixels[pixels[:, 3] > 0][:, :3]
    pixels = pixels[keep(pixels)]
    order = np.argsort(lightness(pixels))
    bins = np.array_split(pixels[order], BINS)

    return np.array([np.median(part, axis=0) for part in bins])


def matched(parts, ramp, strength):
    ranks = np.sort(lightness(stone_pixels(parts)))

    def change(cell):
        out = cell.astype(np.float64)
        rgb = out[..., :3]
        stone = (out[..., 3] > 0) & ~greenish(rgb)
        rank = np.searchsorted(ranks, lightness(rgb[stone])) / len(ranks)
        target = ramp[np.clip((rank * BINS).astype(int), 0, BINS - 1)]
        rgb[stone] = rgb[stone] * (1 - strength) + target * strength

        return np.clip(np.rint(out), 0, 255).astype(np.uint8)

    return each(parts, change)


def shifted(parts, hue, saturation, value):
    def change(cell):
        out = cell.copy()
        stone = (cell[..., 3] > 0) & ~greenish(cell[..., :3].astype(int))
        for y, x in zip(*np.where(stone)):
            h, s, v = colorsys.rgb_to_hsv(*(cell[y, x, :3] / 255))
            h = h + (hue - h) * 0.6
            out[y, x, :3] = np.rint(np.array(colorsys.hsv_to_rgb(h, s * saturation, v * value)) * 255)

        return out

    return each(parts, change)


def lifted(parts, outline, share=0.38):
    # joint pixels (about as dark as the outline) one step toward the stone's middle colour
    stone = stone_pixels(parts)
    middle = np.median(stone, axis=0)
    limit = lightness(outline[:3].astype(np.float64)) + 0.35 * (lightness(middle) - lightness(outline[:3]))
    joint = outline[:3] * (1 - share) + middle * share

    def change(cell):
        out = cell.copy()
        dark = (cell[..., 3] > 0) & (lightness(cell[..., :3].astype(np.float64)) < limit)
        out[dark, :3] = np.rint(joint).astype(np.uint8)

        return thinned(out, dark, middle)

    return each(parts, change)


def thinned(cell, dark, middle):
    # a joint two pixels thick keeps its outer pixel; the inner one becomes the stone's shadow
    out = cell.copy()
    shadow = np.rint(middle * 0.8).astype(np.uint8)
    inner_row, inner_column = dark[-2] & dark[-1], dark[:, -2] & dark[:, -1]
    out[-2, inner_row, :3] = shadow
    out[inner_column, -2, :3] = shadow

    return out


def plained(cell, rows=slice(2, 14), columns=slice(2, 14), spread=34):
    # a stone's odd pixels (a glint, a crack, a stain) given its own plain colour
    out = cell.copy()
    area = cell[rows, columns, :3].astype(np.float64)
    plain = np.median(area.reshape(-1, 3), axis=0)
    far = np.sqrt(((area - plain) ** 2).sum(axis=-1)) > spread * 1.3
    odd = (np.abs(lightness(area) - lightness(plain)) > spread) | far
    patch = out[rows, columns]
    patch[odd, :3] = np.rint(plain).astype(np.uint8)

    return out
