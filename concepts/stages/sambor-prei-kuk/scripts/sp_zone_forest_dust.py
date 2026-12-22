"""What the Dry Forest's dead tree throws up as it lands: the dust of rotten wood and dry leaves, straw gold where the
sun is on it and grey teal under its puffs, in three clouds of their own shapes so no two that stand side by side
are one. Each goes in rags that tear from its lee side first, never in ribs or dots.

    assets/sprites/fx/deadwoodPlume.png   where its crown strikes: tall, leaning on the way it fell
    assets/sprites/fx/deadwoodPuff.png    along its trunk and off the gully's floor
    assets/sprites/fx/deadwoodWisp.png    a low rag of it running over the ground

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_dust.py
"""
import numpy as np
from scipy import ndimage

from sp_topples import saved
from sp_topples_cut import FX
from sp_topples_dust import Cloud, mottled, shaded, swelling
from sp_topples_fall import strip
from sp_topples_shape import picture

TONES = np.array([(250, 236, 190), (232, 206, 146), (208, 178, 122), (164, 146, 108), (118, 122, 108)], np.uint8)
FRAMES = 11
CLOUDS = {
    'deadwoodPlume': Cloud((112, 104), (52, 98), puffs=27, wide=35, tall=76, radii=(6, 14), seed=23),
    'deadwoodPuff': Cloud((72, 56), (36, 51), puffs=14, wide=24, tall=34, radii=(5, 10), seed=8),
    'deadwoodWisp': Cloud((64, 28), (30, 24), puffs=11, wide=24, tall=10, radii=(3, 7), seed=31),
}


def rags(solid, cloud, share):
    """what is left of it: it goes from its lee side and its top first, in pieces of every size"""
    spent = 0.84 * max(0, (share - 0.26) / 0.74) ** 0.75
    if not spent:
        return solid

    height, width = solid.shape
    ys, xs = np.mgrid[0:height, 0:width]
    windward = (width - xs) / width * 0.5 + (ys / height) * 0.5
    lumps = 0.7 * mottled(cloud.size, 13, cloud.seed) + 0.3 * mottled(cloud.size, 6, cloud.seed + 1)
    deep = np.minimum(1, ndimage.distance_transform_edt(solid) / 10)
    left = solid & (0.5 * np.roll(lumps, round(-9 * share), axis=0) + 0.24 * deep + 0.34 * windward > spent)
    pieces, count = ndimage.label(left)
    sizes = ndimage.sum(left, pieces, range(1, count + 1))

    return left & np.isin(pieces, [i + 1 for i, size in enumerate(sizes) if size >= 7])


def frame(cloud, i):
    share = (i + 0.7) / FRAMES
    skin = swelling(cloud, share)
    left = rags(skin > 0, cloud, share)
    canvas = np.zeros((*skin.shape, 4), np.uint8)
    canvas[left] = np.dstack([TONES[shaded(cloud, skin, share * 0.6)], np.full(skin.shape, 255, np.uint8)])[left]

    return picture(canvas)


if __name__ == '__main__':
    for name, cloud in CLOUDS.items():
        saved(strip([frame(cloud, i) for i in range(FRAMES)]), FX / f'{name}.png', 16)
        print(f'  frame {cloud.size}, foot {cloud.foot}')
