"""The strip that hangs under a bank the river has cut into, for a ride or a block that falls: clods of its own
earth with their stones in them, each a different depth, and roots between them."""
import numpy as np
from PIL import Image

from bm_kit_atlas import stacked
from bm_kit_matter import noise, paint

TALL, FROM = 34, 96
# (middle, how wide, how far down) of every clod
CLODS = (
    (16, 30, 24), (45, 18, 13), (74, 34, 30), (103, 14, 9), (128, 26, 21), (163, 36, 27), (190, 13, 12), (221, 30, 32), (249, 16, 10), (280, 34, 23),
    (309, 17, 15), (342, 32, 29), (370, 18, 12),
)
HAIRS = ((33, 22), (58, 28), (92, 19), (113, 25), (145, 31), (181, 24), (205, 20), (238, 29), (262, 18), (297, 27), (325, 22), (359, 26))


def reach_of(width, seed):
    columns = np.arange(width)
    out = np.full(width, 5.0)
    for middle, wide, deep in CLODS:
        away = np.abs((columns - middle + width / 2) % width - width / 2) / (wide / 2)
        out = np.maximum(out, deep * np.clip(1 - away ** 2.6, 0, 1))

    return np.round(out + noise((width, 32), (3, 9), seed)[0] * 2.2).astype(int)


def clods(art, wood, seed):
    width = art.shape[1]
    rows, reach = np.arange(TALL)[:, None], reach_of(width, seed)
    solid = rows < reach[None]
    body = art[FROM:FROM + TALL].copy()

    # a clod is darker toward its foot and its right side, a flat step at a time
    turned = solid & (~np.roll(solid, -2, 0) | ~np.roll(solid, -2, 1) | (rows > reach[None] * 0.7))
    body[turned, :3] = (body[turned, :3] * np.array((0.62, 0.6, 0.66))).astype(np.uint8)
    body[~solid] = 0

    hairs = np.full((TALL, width), np.nan)
    random = np.random.default_rng(seed)
    for x, long in HAIRS:
        at = float(x)
        for down in range(min(long, TALL)):
            hairs[down, round(at) % width] = 3.2 - down * 0.06
            at += random.choice((-0.6, 0, 0, 0.5))

    return Image.fromarray(stacked(paint(hairs, wood), body))
