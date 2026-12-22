"""The wall of gold brick dust a fall throws up, and the low roll of it that runs before it.

The dust is drawn after Krea's own billows (sp-fx-dust-burst): a few round puffs heaped into one cloud,
lit from the upper left on the painting's five tones, its feet and the creases between its puffs in shade.
Drawn, not cut, because the five painted clouds are five other clouds: these burst, rise and tear into
rags as one, every pixel of them solid or clear.
"""
import math
import random
import subprocess
from dataclasses import dataclass

import numpy as np
from PIL import Image
from scipy import ndimage

from sp_topples_cut import CACHE, PIXELIZE, painted
from sp_topples_shape import picture

# brick dust in the sun, which the painting's warmer tones are brought half way to
DRIER = [(248, 226, 172), (238, 200, 132), (216, 168, 102), (184, 130, 80), (146, 98, 66)]
# how lit a pixel must be for each step of the painting's five tones, brightest first
STEPS = (0.78, 0.56, 0.36, 0.17)
SUN = np.array((-0.34, -0.78, 0.52))


@dataclass(frozen=True)
class Cloud:
    size: tuple
    # the pixel of every frame on the line it bursts out of
    foot: tuple
    puffs: int
    wide: int
    tall: int
    # the least and the most a puff is across at its foot, halved
    radii: tuple
    seed: int


# few puffs, so it stands as lumps with air between them and not as one blob
WALL = Cloud((96, 96), (48, 90), puffs=15, wide=36, tall=60, radii=(9, 15), seed=11)
ROLL = Cloud((96, 40), (48, 36), puffs=22, wide=36, tall=15, radii=(6, 10), seed=4)


def painted_tones():
    """the painting's five tones, light to dark, its plum ones warmed to umber"""
    CACHE.mkdir(exist_ok=True)
    name = 'sp-fx-dust-burst'
    subprocess.run(
        [str(PIXELIZE), str(painted(name)), '--colours', '24', '--width', '292', '--out', str(CACHE)],
        check=True, capture_output=True,
    )

    rgb = np.asarray(Image.open(CACHE / f'{name}_00001_-pixel.png').convert('RGB')).reshape(-1, 3).astype(int)
    rgb = rgb[rgb.sum(axis=1) > 150]
    order = np.argsort(rgb.sum(axis=1))[::-1]
    tones = np.array([np.median(band, axis=0) for band in np.array_split(rgb[order], 5)])

    return tones + (np.array(DRIER) - tones) * 0.5


def out_quick(share):
    return 1 - (1 - min(1, max(0, share))) ** 2.6


def mottled(size, cell, seed):
    """soft lumps of light and dark about `cell` pixels across, as much of each step from 0 to 1"""
    width, height = size
    grid = np.random.default_rng(seed).random((height // cell + 4, width // cell + 4))
    smooth = ndimage.zoom(grid, cell, order=3)[:height, :width]

    return smooth.argsort(axis=None).argsort().reshape(smooth.shape) / smooth.size


def heaped(cloud):
    """where each puff comes to: big ones along its foot, smaller ones up its leaning crown, far to near"""
    chance = random.Random(cloud.seed)
    puffs = []
    for i in range(cloud.puffs):
        high = ((i * 0.7549 + 0.3) % 1) ** 1.35
        side = (i * 0.5698 + 0.13) % 1 * 2 - 1
        puffs.append({
            'x': side * math.sqrt(1 - 0.86 * high) * cloud.wide + 0.13 * cloud.tall * high,
            'rise': cloud.tall * high,
            'radius': chance.uniform(*cloud.radii) * (1 - 0.42 * high),
            'drift': side * chance.uniform(2, 9),
            'wobble': chance.uniform(0, 6.3),
            'starts': 0.12 * high * chance.random(),
            'near': 1 - high + chance.uniform(-0.25, 0.25),
        })

    return sorted(puffs, key=lambda each: each['near'])


def swelling(cloud, share):
    """how far each pixel of the cloud swells toward the eye, 0 in clear air: a skin over all its puffs"""
    width, height = cloud.size
    ys, xs = np.mgrid[0:height, 0:width] + 0.5
    skin = np.zeros((height, width))
    for each in heaped(cloud):
        grown = out_quick((share - each['starts']) * 2.7)
        radius = each['radius'] * (0.35 + 0.65 * grown)
        x = cloud.foot[0] + each['x'] * (0.5 + 0.5 * grown) + each['drift'] * share
        y = cloud.foot[1] - 0.6 * radius - each['rise'] * grown
        dx, dy = (xs - x) / radius, (ys - y) / (radius * 0.9)
        turn = np.arctan2(dy, dx)
        far = np.hypot(dx, dy) / (1 + 0.09 * np.sin(3 * turn + each['wobble']) + 0.07 * np.sin(5 * turn - each['wobble']))
        bulge = radius * np.sqrt(np.clip(1 - far * far, 0, 1))
        skin = np.maximum(skin, np.where(far < 1, 0.85 * bulge + 4 + 7 * each['near'], 0))

    skin[cloud.foot[1] + 2:] = 0

    return skin


def torn(solid, spent, cloud, share):
    """what is left of it once `spent`: it thins from its edges in and in holes, in rags, never in dots"""
    if spent <= 0:
        return solid

    depth = np.minimum(1, ndimage.distance_transform_edt(solid) / 12)
    drift = round(-10 * share)
    rags = 0.62 * mottled(cloud.size, 11, cloud.seed) + 0.38 * mottled(cloud.size, 5, cloud.seed + 1)
    left = solid & (0.72 * np.roll(rags, drift, axis=0) + 0.28 * depth > spent)
    lumps, count = ndimage.label(left)
    sizes = ndimage.sum(left, lumps, range(1, count + 1))

    return left & np.isin(lumps, [i + 1 for i, size in enumerate(sizes) if size >= 5])


def thinned(left, cloud, spent):
    """the higher it has risen the more air shows through it, in uneven clumps a few pixels wide, never in every
    other pixel: a pattern so even shows as a net of squares"""
    up = (cloud.foot[1] - np.arange(cloud.size[1])[:, None]) / (cloud.tall + cloud.radii[1])
    thin = up * 0.7 + spent * 0.9
    clumps = 0.6 * mottled(cloud.size, 4, cloud.seed + 3) + 0.4 * mottled(cloud.size, 7, cloud.seed + 4)
    kept = left & (clumps > np.clip((thin - 0.66) * 1.5, 0, 0.8))
    lumps, count = ndimage.label(kept)
    sizes = ndimage.sum(kept, lumps, range(1, count + 1))

    return kept & np.isin(lumps, [i + 1 for i, size in enumerate(sizes) if size >= 4])


def shaded(cloud, skin, spent):
    """the step of the five tones each pixel is on: bright where it swells to the sun, dark in its folds
    and along its foot; as it thins the light and the dark both go out of it"""
    solid = skin > 0
    soft = ndimage.gaussian_filter(skin, 0.8) / np.maximum(0.35, ndimage.gaussian_filter(solid.astype(float), 0.8))
    down, across = np.gradient(soft)
    facing = (SUN[2] - SUN[1] * down - SUN[0] * across) / np.sqrt(1 + down**2 + across**2)

    folds = np.clip((ndimage.gaussian_filter(soft, 4) - soft) / 7, 0, 1) * solid
    up = (cloud.foot[1] - np.arange(cloud.size[1])[:, None]) / (cloud.tall + cloud.radii[1])
    lit = 0.4 + 0.42 * facing + 0.5 * (up - 0.4) - 0.7 * folds + 0.1 * (mottled(cloud.size, 3, cloud.seed + 2) - 0.5)
    lit = lit + (0.6 - lit) * 0.35 * spent

    return sum((lit < step).astype(int) for step in STEPS)


def dust_frames(cloud, count=12):
    """a burst out of the line it struck, a heaped cloud, then rags of it drifting up as they tear"""
    tones, frames = painted_tones(), []
    for i in range(count):
        share = (i + 0.7) / count
        # it tears soon after it heaps, so it never hides the fight for long
        spent = 0.95 * max(0, (share - 0.24) / 0.58) ** 1.0
        skin = swelling(cloud, share)
        left = thinned(torn(skin > 0, spent, cloud, share), cloud, spent)
        canvas = np.zeros((cloud.size[1], cloud.size[0], 4), np.uint8)
        canvas[left] = np.dstack([tones[shaded(cloud, skin, spent)], np.full(skin.shape, 255)])[left]
        frames.append(picture(canvas))

    return frames
