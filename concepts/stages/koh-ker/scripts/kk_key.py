"""Krea's flat ground behind a Koh Ker sheet runs from true magenta to a crimson with little blue
in it, and drifts across one picture, so the game's magenta key leaves whole sheets uncut. This
key reads the ground's own colour from the picture's border, fits its drift across the picture,
and clears what lies near it, un-mixing the edge pixels so no rim of the ground is left on a piece.
"""
from pathlib import Path

import numpy as np
from PIL import Image

PAINTINGS = Path.home() / 'ComfyUI-Shared/output/koh-ker'
# colour distance from the ground: clear inside CLEAR, solid past SOLID, a mix between
CLEAR, SOLID = 26.0, 58.0
FIRST_PASS = 48.0


def painting(name):
    return Image.open(PAINTINGS / f'{name}_00001_.png').convert('RGB')


def border_colour(values, band=6):
    edge = np.concatenate([values[:band].reshape(-1, 3), values[-band:].reshape(-1, 3),
                           values[:, :band].reshape(-1, 3), values[:, -band:].reshape(-1, 3)])
    # the ground is the border's pink: paint that touches a border is left out
    pink = (edge[:, 0] > 140) & (edge[:, 1] < 110) & (edge[:, 0] - edge[:, 1] > 80) & (edge[:, 2] > 50)

    return np.median(edge[pink] if pink.sum() > 50 else edge, axis=0)


def fitted_ground(values, first):
    # the ground's colour as a plane across the picture, fitted to what the first pass calls ground
    height, width = values.shape[:2]
    ys, xs = np.mgrid[0:height, 0:width]
    ground = np.sqrt(((values - first) ** 2).sum(axis=2)) < FIRST_PASS
    design = np.column_stack([xs[ground] / width, ys[ground] / height, np.ones(ground.sum())])
    full = np.dstack([xs / width, ys / height, np.ones((height, width))])
    planes = [np.linalg.lstsq(design, values[..., channel][ground], rcond=None)[0] for channel in range(3)]

    return np.dstack([full @ plane for plane in planes])


def shadow(paint):
    # the shadow Krea lays under a thing on the ground is the ground's pink gone dark: purple and
    # plum, which no piece is painted in (every prompt says no pink, no purple)
    red, green, blue = paint[..., 0], paint[..., 1], paint[..., 2]

    return (np.minimum(red, blue) - green > 42) & (blue > 0.6 * red)


def keyed(name, box=None):
    image = painting(name)
    image = image.crop(box) if box else image
    values = np.asarray(image, dtype=np.float64)
    ground = fitted_ground(values, border_colour(values))
    distance = np.sqrt(((values - ground) ** 2).sum(axis=2))
    share = np.clip((distance - CLEAR) / (SOLID - CLEAR), 0, 1)
    safe = np.maximum(share, 1e-6)[..., None]
    paint = np.clip((values - (1 - share[..., None]) * ground) / safe, 0, 255)
    alpha = np.where(share <= 0.05, 0, share * 255)
    alpha[shadow(paint)] = 0

    return Image.fromarray(np.clip(np.rint(np.dstack([paint, alpha])), 0, 255).astype(np.uint8), 'RGBA')
