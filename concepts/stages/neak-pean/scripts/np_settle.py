"""Few, firm colours again. Toning and haze split one painted colour into dozens a player cannot tell
apart, and the picture turns soft and smooth. This puts the near ones back onto the most used of them.

    from np_settle import settled
    save(settled(graded(tree, ...)), 'dress/gl-gate-tree.png')      # last step of a cutter

    np_settle.py <png...> [--near 0.03] [--out folder]               # try it, and see the count
"""
import argparse
from pathlib import Path

import numpy as np
from PIL import Image

NEAR = 0.03


def eyes(rgb):
    """OKLab: equal steps there look like equal steps."""
    part = np.asarray(rgb, float) / 255
    line = np.where(part <= 0.04045, part / 12.92, ((part + 0.055) / 1.055) ** 2.4)
    cones = np.cbrt(line @ np.array([[0.4122, 0.2119, 0.0883], [0.5363, 0.6807, 0.2817], [0.0515, 0.1074, 0.6300]]))

    return cones @ np.array([[0.2105, 1.9780, 0.0259], [0.7936, -2.4286, 0.7828], [-0.0041, 0.4506, -0.8087]])


def firm(colours, counts, near):
    """Each colour goes to the most used one within `near`; a rare colour unlike all others stays."""
    seen = eyes(colours)
    order = np.argsort(-counts)
    goes_to = np.arange(len(colours))
    leaders = []
    for index in order:
        if leaders:
            gaps = np.linalg.norm(seen[leaders] - seen[index], axis=1)
            nearest = int(gaps.argmin())
            if gaps[nearest] < near:
                goes_to[index] = leaders[nearest]
                continue

        leaders.append(index)

    return goes_to


def settled(picture, near=NEAR):
    pixels = np.asarray(picture.convert('RGBA')).copy()
    solid = pixels[..., 3] > 0
    if not solid.any():
        return picture

    colours, index, counts = np.unique(pixels[solid][:, :3], axis=0, return_inverse=True, return_counts=True)
    pixels[solid, :3] = colours[firm(colours, counts, near)][index.reshape(-1)]

    return Image.fromarray(pixels)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('pictures', nargs='+', type=Path)
    parser.add_argument('--near', type=float, default=NEAR)
    parser.add_argument('--out', type=Path, required=True)
    asked = parser.parse_args()
    asked.out.mkdir(parents=True, exist_ok=True)

    for path in asked.pictures:
        before = Image.open(path).convert('RGBA')
        after = settled(before, asked.near)
        after.save(asked.out / path.name, optimize=True)
        print(path.name, len(before.getcolors(1 << 24)), '->', len(after.getcolors(1 << 24)), 'colours')


if __name__ == '__main__':
    main()
