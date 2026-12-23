"""No tree of the wood stands as straight as a post: each stem (bm_scene_field_giants.tree) leans and bends its own way,
draws in as it goes up, is swollen where it lost a bough, has a strangler fig's roots down it, and moss on one side."""
import numpy as np

from bm_kit_matter import noise
from bm_scene_field_rebark import edges
from bm_scene_field_roots import limb

ROOM = 34


def bent(light, lean, bow, narrow, seed):
    """`lean`: how far its top stands off its foot; `bow`: how far its middle does; `narrow`: how much of its width is
    left at the top. Its edge wanders by a pixel in runs."""
    tall, wide = light.shape
    up = 1 - np.arange(tall) / tall
    uneven = noise((16, tall), (16, 21), seed)[:, 0]
    middle = wide / 2 + ROOM + lean * up ** 1.3 + bow * np.sin(np.pi * up) + np.round(uneven * 1.2)
    share = 1 - (1 - narrow) * np.clip(up * 1.25, 0, 1)
    column = np.arange(wide + 2 * ROOM)[None]
    source = np.floor((column - middle[:, None]) / share[:, None] + wide / 2).astype(int)
    inside = (source >= 0) & (source < wide)
    out = np.where(inside, light[np.arange(tall)[:, None], np.clip(source, 0, wide - 1)], np.nan)

    return out


def across(light, share, row):
    """The column of a place on the stem, -1 its left edge and 1 its right one."""
    left, right = (side[int(np.clip(row, 0, len(light) - 1))] for side in edges(light))

    return (left + right) / 2 + share * (right - left) / 2


def swollen(light, burls, seed):
    """Burls out of its side, (share across, row, half its size): bark drawn round them."""
    for i, (share, row, size) in enumerate(burls):
        x, side = across(light, share, row), np.sign(share)
        limb(light, [(x - side * 2, row - size * 2.4, size * 0.4), (x, row - size * 0.8, size * 0.9), (x + side * 0.6, row + size * 0.5, size),
                     (x - side * 2, row + size * 2.6, size * 0.4)], seed + i, 0.5, contrast=0.36, ink=None, flow=True)

    return light


def strangled(light, ways, seed):
    """A fig's roots, each as (share across, row, half its width) down the stem to the ground beside it."""
    for i, way in enumerate(ways):
        limb(light, [(across(light, share, row), row, half) for share, row, half in way], seed + 40 + i, 0.72, contrast=0.36, ink=0.1, flow=True)

    return light


def grown(light, seed, lean=0, bow=0, narrow=0.86, burls=(), ways=()):
    return strangled(swollen(bent(light, lean, bow, narrow, seed), burls, seed), ways, seed)


def moss_side(light, seed, side='left', rows=(30, 150), deep=5):
    """Moss down one side of it in ragged tongues; its light, NaN where there is none."""
    tall = len(light)
    out = np.full(light.shape, np.nan)
    ends = edges(light)[side != 'left']
    long, short = noise((16, tall), (16, 13), seed)[:, 0], noise((16, tall), (16, 2.2), seed + 1)[:, 0]
    step = 1 if side == 'left' else -1
    for row in range(rows[0], min(rows[1], tall)):
        fade = min(1, (row - rows[0]) / 24, (rows[1] - row) / 14)
        reach = int(round(deep * (0.5 + 0.8 * long[row] + 0.4 * short[row]) * fade))
        for i in range(reach):
            x = ends[row] + step * i
            if 0 <= x < light.shape[1] and not np.isnan(light[row, x]):
                out[row, x] = np.clip((0.78 if side == 'left' else 0.42) - 0.09 * i + 0.16 * short[row], 0.1, 1)

    return out
