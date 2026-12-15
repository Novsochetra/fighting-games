"""Wall dressing for quality round 3 (fix 5 and the worth-doing list), in dress/:

- `top-streak-a`, `-b` (new): the Upper Tiers' lichen streaks at a contrast that shows on the
  cream kit (`top-lichen-a`, `-b` pressed apart and darkened);
- `top-gap` (new, 16 x 16): a block fallen out of the wall, its dark hole outlined, its lower lip
  lit, a broken piece of it lying in its foot;
- `tier-crowbar`: its blue steel turned to rusty iron, so no blue mark sits in a honey wall.

    python3 at_dress_walls.py   (reads from git HEAD)
"""
import numpy as np
from PIL import Image

from at_dress import DRESS, committed
from at_dress_fix import kit_tones

RUST = np.array([96, 62, 44])


def streak(piece, contrast=1.9, value=0.85):
    out = piece.astype(np.float64)
    solid = out[..., 3] > 0
    mean = out[solid][:, :3].mean(axis=0)
    out[solid, :3] = (mean + (out[solid, :3] - mean) * contrast) * value

    return np.clip(np.rint(out), 0, 255).astype(np.uint8)


def gap(stone, size=16):
    dark, middle, light = stone
    out = np.zeros((size, size, 4), dtype=np.uint8)
    hole = dark * 0.5 + middle * 0.2
    for y in range(size):
        for x in range(size):
            if x in (0, size - 1) or y == 0:
                colour = dark
            elif y == size - 1:
                colour = light
            elif y >= size - 4 and 3 <= x <= 9:
                colour = middle * (1.1 if y == size - 4 else 0.85)
            elif y == 1 or x == 1:
                colour = hole * 0.75
            else:
                colour = hole
            out[y, x, :3] = np.clip(np.rint(colour), 0, 255)
            out[y, x, 3] = 255

    return out


def rusted(piece):
    out = piece.astype(np.float64)
    solid = out[..., 3] > 0
    blue = solid & (out[..., 2] > out[..., 0] + 8)
    light = out[..., :3].sum(axis=2) / (3 * 128.0)
    out[blue, :3] = RUST * light[blue][:, None]

    return np.clip(np.rint(out), 0, 255).astype(np.uint8)


def save(piece, name):
    Image.fromarray(piece, 'RGBA').save(DRESS / f'{name}.png', optimize=True)


if __name__ == '__main__':
    save(streak(committed(DRESS / 'top-lichen-a.png')), 'top-streak-a')
    save(streak(committed(DRESS / 'top-lichen-b.png')), 'top-streak-b')
    save(gap(kit_tones('upper')), 'top-gap')
    save(rusted(committed(DRESS / 'tier-crowbar.png')), 'tier-crowbar')
    print('drawn top-streak-a top-streak-b top-gap tier-crowbar')
