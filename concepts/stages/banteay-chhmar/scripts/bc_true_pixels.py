"""Whether a picture is true pixel art, and what makes a painting so: few colours, no half-clear pixel, and no pixel that
lies alone. `~/flux3-env/bin/python bc_true_pixels.py [folder or file ...]` measures pictures, the worst first."""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

LEVEL = 256


def around(values, reach):
    """the sum of the square of `2 * reach + 1` round each pixel"""
    for axis in (0, 1):
        values = sum(np.roll(values, step, axis) for step in range(-reach, reach + 1))

    return values


def evened(rgb, solid, reach=26):
    """a pixel takes the mean of the neighbours that are nearly its own colour, so grain goes and edges stay"""
    total, count = rgb.copy(), np.ones(rgb.shape[:2])
    for down in (-1, 0, 1):
        for right in (-1, 0, 1):
            near = np.roll(rgb, (down, right), (0, 1))
            alike = solid & np.roll(solid, (down, right), (0, 1)) & (np.abs(near - rgb).max(axis=-1) < reach)
            total += near * alike[..., None]
            count += alike

    return total / count[..., None]


def neighbours(index):
    padded = np.pad(index, 1, constant_values=-1)
    tall, wide = index.shape
    sides = [(y, x) for y in range(3) for x in range(3) if (y, x) != (1, 1)]

    return np.stack([padded[y:y + tall, x:x + wide] for y, x in sides])


def joined(index, colours, fewest=2, passes=3):
    """a pixel with fewer than `fewest` of its own colour round it takes the commonest colour there, the nearest of equals"""
    for _ in range(passes):
        near = neighbours(index)
        lone = (index >= 0) & ((near == index).sum(axis=0) < fewest)
        for y, x in np.argwhere(lone):
            found, count = np.unique(near[:, y, x][near[:, y, x] >= 0], return_counts=True)
            if len(found):
                far = np.abs(colours[found].astype(int) - colours[index[y, x]]).sum(axis=1)
                index[y, x] = found[np.lexsort((far, -count))[0]]

    return index


def numbered(picture):
    """a number for the colour of each pixel, -1 where it is clear, and the colours"""
    values = np.asarray(picture.convert('RGBA')).astype(int)
    packed = values[..., 0] * LEVEL ** 2 + values[..., 1] * LEVEL + values[..., 2]
    solid = values[..., 3] > 0
    index = np.full(packed.shape, -1)
    found, index[solid] = np.unique(packed[solid], return_inverse=True)
    colours = np.stack([found // LEVEL ** 2, found // LEVEL % LEVEL, found % LEVEL], axis=-1)

    return index, colours


def settled(index, colours, grain):
    """a lone pixel within `grain` of a neighbour's colour is grain and takes it; one further off is a carved line or a
    glint, and stays"""
    near = neighbours(index)
    lone = (index >= 0) & ((near == index).sum(axis=0) == 0)
    for y, x in np.argwhere(lone):
        found = near[:, y, x][near[:, y, x] >= 0]
        if len(found):
            far = np.abs(colours[found].astype(int) - colours[index[y, x]]).sum(axis=1)
            if far.min() <= grain:
                index[y, x] = found[far.argmin()]

    return index


def cleaned(picture, colours, grain=64):
    """a painting on its own pixels as true pixel art: at most `colours` of them, nothing half clear, no grain"""
    values = np.asarray(picture.convert('RGBA'))
    solid = values[..., 3] > 127
    drawn = Image.fromarray(values[solid][None, :, :3])
    inks = drawn.quantize(colours, Image.Quantize.MEDIANCUT, kmeans=4).convert('RGB')
    rgb = np.zeros_like(values[..., :3])
    rgb[solid] = np.asarray(inks)[0]

    index, found = numbered(Image.fromarray(np.dstack([rgb, solid * np.uint8(255)])))
    out = np.zeros_like(values)
    out[solid, :3] = found[settled(index, found, grain)][solid]
    out[solid, 3] = 255

    return Image.fromarray(out)


def measured(picture):
    """(colours, half-clear pixels, the share of pixels with none of their own colour beside them)"""
    index, colours = numbered(picture)
    alpha = np.asarray(picture.convert('RGBA'))[..., 3]
    lone = (index >= 0) & ((neighbours(index) == index).sum(axis=0) == 0)

    return len(colours), int(((alpha > 0) & (alpha < 255)).sum()), lone.sum() / max(1, (index >= 0).sum())


def main(paths):
    files = [file for path in map(Path, paths) for file in (sorted(path.rglob('*.png')) if path.is_dir() else [path])]
    rows = sorted(((*measured(Image.open(file)), file) for file in files), key=lambda row: -row[2])
    for colours, soft, lone, file in rows:
        print(f'{lone:6.1%} alone  {colours:5} colours  {soft:6} half clear  {file.parent.name}/{file.name}')


if __name__ == '__main__':
    main(sys.argv[1:])
