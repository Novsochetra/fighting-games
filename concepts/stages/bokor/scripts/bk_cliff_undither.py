# the cable ride's cliff (shaft-cliff-tall.png) and the Heath's rock hung under it, cut from the
# same picture (dress/heath-skirt-*), kept two bands of even dither from its old veil (round 3,
# M3): a chequer seam across the rock, and its foot dissolving in a chequer of holes. The seam is
# smoothed out of the rock and matched to it, and the foot fades out in soft alpha instead, so the
# fog layers in front give the only soft edge (run once, on the pictures as cut)
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

GAME = Path(__file__).resolve().parents[4] / 'apps/web/games/steel-and-dust/assets/backdrops/bokor'
# each picture: its seam's rows (none on the narrow side piece) and its foot's
PICTURES = {
    'shaft-cliff-tall.png': ((392, 408), (512, 554)),
    'dress/heath-skirt-cliff.png': ((326, 342), (446, 488)),
    'dress/heath-skirt-side.png': (None, (446, 488)),
}
FOG = np.array((226, 234, 232))
# how far above the foot the rock starts to pale into the cloud, and how pale it gets
MIST_REACH = 48
MIST = 0.6


def matched(values, seam):
    # the old veil left the seam paler than the rock round it
    top, bottom = seam
    rock = values.astype(float)
    above = ndimage.uniform_filter(rock[top - 8 : top, :, :3].mean(axis=0), size=(15, 1))
    below = ndimage.uniform_filter(rock[bottom : bottom + 8, :, :3].mean(axis=0), size=(15, 1))
    for y in range(top, bottom):
        share = (y - top) / (bottom - top)
        target = above * (1 - share) + below * share
        here = ndimage.uniform_filter(rock[y, :, :3], size=(15, 1))
        values[y, :, :3] = np.clip(rock[y, :, :3] * target / np.maximum(here, 1), 0, 255)


def smooth_seam(values, seam):
    top, bottom = seam
    band = values[top - 4 : bottom + 4].astype(float)
    for channel in range(3):
        band[..., channel] = ndimage.median_filter(band[..., channel], size=(7, 3))

    values[top:bottom, :, :3] = band[4:-4, :, :3]
    matched(values, seam)
    rock = (values[top - 1, :, 3] > 0) & (values[bottom, :, 3] > 0)
    values[top:bottom, :, 3] = np.where(rock[None, :], 255, values[top:bottom, :, 3])


def soft_foot(values, foot):
    top, bottom = foot
    rock = values[top - 1, :, 3] > 0
    for y in range(top, bottom):
        share = 1 - (y - top) / (bottom - top)
        filled = ndimage.median_filter(values[y, :, :3].astype(float), size=(3, 1))
        values[y, :, :3] = np.where(values[y, :, 3:] > 0, values[y, :, :3], filled)
        values[y, :, 3] = np.where(rock, round(255 * share**1.5), 0)


def misted(values, foot):
    # so no straight edge between the rock's lit faces and shadows shows through the fog floor
    top = foot[0] - MIST_REACH
    height = values.shape[0]
    share = np.clip((np.arange(height) - top) / (height - top), 0, 1)[:, None, None] * MIST
    values[..., :3] = (values[..., :3] * (1 - share) + FOG * share).round()


def main():
    for name, (seam, foot) in PICTURES.items():
        path = GAME / name
        values = np.asarray(Image.open(path).convert('RGBA')).copy()
        if seam:
            smooth_seam(values, seam)

        soft_foot(values, foot)
        misted(values, foot)

        Image.fromarray(values, 'RGBA').save(path, optimize=True)
        print(name, 'seam smoothed, foot faded')


if __name__ == '__main__':
    main()
