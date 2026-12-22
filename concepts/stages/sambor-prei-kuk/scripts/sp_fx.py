"""Light and dust. `fx/<name>.png` is added onto the picture unless the list says it is laid over it;
black is clear, each glow steps down over a few dithered levels, and nothing is blurred.

    halo-torch, halo-fire, halo-lamp, halo-candle, halo-day       round glows; halo-lantern is hollow round its clay
    pool-torch, pool-lamp, pool-day, wash-torch, wash-lamp        light on a floor, light on a wall
    shaft-a, shaft-b, shaft-short, shaft-day                      sun shafts, all leaning 0.45 to the right
    dapple-a, -b                  sun through leaves on a floor seen edge on
    motes-a, motes-b              gold specks in a shaft
    glare, sparkle, glint-row     noon on stone and water
    ring-0..2, water-wash         a ring opening on water, light thrown up from it
    dust-strip, dust-wisp, dust-trickle      laid over: dust along the ground (tiles every 256), a wisp, a fall of grit

glow-halo at the folder's root is what every `lit` flame breathes in.

    python3 sp_fx.py [--look]
"""
import sys

import numpy as np
from PIL import Image
from scipy import ndimage

import sp_art as art
from sp_dress_kit import FOLDER, contact

BAYER = np.array([[0, 8, 2, 10], [12, 4, 14, 6], [3, 11, 1, 9], [15, 7, 13, 5]]) / 16 + 1 / 32
LEVELS = 6
LEAN = 0.45
FIRE, TORCH, LAMP, CANDLE = (255, 146, 58), (255, 176, 84), (255, 198, 108), (255, 214, 130)
SUN, DAY, WATER, DUST = (255, 226, 160), (226, 236, 222), (214, 236, 214), (236, 214, 164)


def dithered(cover, levels=LEVELS):
    height, width = cover.shape
    threshold = BAYER[np.arange(height)[:, None] % 4, np.arange(width)[None, :] % 4]
    level = np.floor(cover * levels)

    return ((level + (threshold < cover * levels - level)) / levels).clip(0, 1)


def picture(values):
    return Image.fromarray(np.clip(np.rint(values), 0, 255).astype(np.uint8), 'RGBA')


def light(cover, colour, peak=1.0):
    cover = dithered(np.clip(cover, 0, 1)) * peak

    return picture(np.dstack([np.array(colour)[None, None] * cover[..., None], np.where(cover > 0, 255, 0)]))


def laid(cover, colour, peak=1.0, shade=None):
    # dust that must show on a bright picture is a cover of its own colour, not an added light
    cover = dithered(np.clip(cover, 0, 1))
    tone = np.broadcast_to(np.array(colour, float), (*cover.shape, 3))
    if shade is not None:
        tone = tone * shade[..., None]

    values = np.dstack([tone, cover * peak * 255])
    values[cover == 0] = 0

    return picture(values)


def grid(width, height):
    ys, xs = np.mgrid[0:height, 0:width]

    return xs.astype(float), ys.astype(float)


def round_glow(width, height, power):
    xs, ys = grid(width, height)
    far = np.hypot((xs - (width - 1) / 2) / (width / 2), (ys - (height - 1) / 2) / (height / 2))

    return np.clip(1 - far, 0, 1) ** power


def lantern_glow(size=34, core=0.2):
    # hollow where the clay hangs in it, so the lamp's own rim and flame are not bleached by their light
    xs, ys = grid(size, size)
    far = np.hypot((xs - size / 2 - 0.5) / 6.5, (ys - size / 2 - 1) / 7.5)

    return light(round_glow(size, size, 1.5) * np.where(far < 1, core, 1), LAMP, 0.75)


def shaft(wide, tall, *, fade=0.35, colour=SUN, peak=0.5, spread=0.18):
    # a shaft is thickest at its top and comes apart into grains toward its foot
    width = round(wide * (1 + spread) + tall * LEAN) + 4
    xs, ys = grid(width, tall)
    down = ys / (tall - 1)
    half = wide / 2 * (1 + spread * down)
    middle = wide / 2 + 2 + ys * LEAN
    across = np.clip((half - np.abs(xs - middle)) / (half * 0.55), 0, 1)
    ridge = 0.82 + 0.18 * np.cos((xs - middle) / max(3, wide / 5))

    return light(across * ridge * (1 - (1 - fade) * down ** 1.1) * np.clip(down * 9 + 0.35, 0, 1), colour, peak)


def dapple(name, width, height, spots):
    # coins of sun, flattened as a floor seen from the side is
    rng = np.random.default_rng(sum(map(ord, name)))
    xs, ys = grid(width, height)
    cover = np.zeros((height, width))
    for _ in range(spots):
        x = width / 2 + rng.normal(0, width / 5)
        y = rng.uniform(1, height - 2)
        reach = rng.uniform(3, 7) * (1 - 0.5 * abs(x - width / 2) / (width / 2))
        cover = np.maximum(cover, np.clip(1.4 - np.hypot((xs - x) / max(1.5, reach), (ys - y) / 1.7), 0, 1) * rng.uniform(0.5, 1))

    return light(cover * (1 - np.abs(xs - width / 2) / (width / 2)) ** 0.4, SUN, 0.75)


def motes(name, width, height, count):
    rng = np.random.default_rng(sum(map(ord, name)))
    values = np.zeros((height, width, 4))
    for _ in range(count):
        x, y, strong = int(rng.integers(1, width - 2)), int(rng.integers(1, height - 2)), rng.uniform(0.3, 1)
        values[y, x] = (*(np.array(SUN) * strong), 255)
        if strong > 0.86:
            values[y, x + 1] = values[y + 1, x] = (*(np.array(SUN) * 0.45), 255)

    return picture(values)


def sparkle(size=13):
    xs, ys = grid(size, size)
    middle = (size - 1) / 2
    across, down = np.abs(xs - middle), np.abs(ys - middle)
    cover = np.clip(1.2 - across / 1.0 - down / (size / 2), 0, 1) + np.clip(1.2 - down / 1.0 - across / (size / 2), 0, 1)

    return light(cover, (255, 246, 214), 1.0)


def ring(step):
    width, height = (14, 24, 36)[step], (5, 7, 9)[step]
    xs, ys = grid(width, height)
    far = np.hypot((xs - (width - 1) / 2) / (width / 2 - 0.5), (ys - (height - 1) / 2) / (height / 2 - 0.4))

    return light((np.abs(far - 0.86) < (0.2, 0.16, 0.13)[step]) * (1 - 0.25 * step), WATER, 0.8)


def water_wash(width=72, height=40):
    # what a sunlit pool throws up a wall: short bright dashes in rows, fewer the higher they are
    rng = np.random.default_rng(5)
    cover = np.zeros((height, width))
    for y in range(2, height, 3):
        for _ in range(round(6 * (y / height) ** 1.3)):
            x, long = int(rng.integers(0, width - 8)), int(rng.integers(3, 10))
            cover[y, x:x + long] = rng.uniform(0.4, 1) * (y / height)
            cover[min(height - 1, y + 1), x + 1:x + long // 2] = 0.4 * y / height

    return light(cover, WATER, 0.75)


def noise(width, height, cell, seed):
    # soft lumps that meet at the left and right ends
    rng = np.random.default_rng(seed)
    field = rng.random((height, width))
    smooth = ndimage.gaussian_filter(field, (cell * 0.5, cell), mode=('nearest', 'wrap'))

    return (smooth - smooth.min()) / (smooth.max() - smooth.min())


def dust(width, height, seed, peak=0.5, colour=DUST):
    # thin ground dust: billows along a foot line that swell and sink, lit on their upper left
    xs, ys = grid(width, height)
    lumps = 0.55 * noise(width, height, 16, seed) + 0.45 * noise(width, height, 6, seed + 1)
    crest = noise(width, 1, 22, seed + 2)[0]
    top = height * (0.78 - 0.62 * crest)
    body = np.clip((ys - top[None]) / (height * 0.42), 0, 1) ** 1.2
    thin = np.clip((height - 1 - ys) / (height * 0.2), 0, 1) ** 0.6
    cover = np.clip(body * (0.25 + 1.1 * lumps) - 0.12, 0, 1) * (0.35 + 0.65 * thin)
    shade = np.clip(1.06 - 0.22 * (lumps < 0.45) - 0.1 * ys / height, 0.7, 1.1)

    return laid(cover, colour, peak, shade)


def puff(box, size, peak=0.7):
    # a painted puff on black, its light turned to cover
    source = np.asarray(art.painting('sp-fx-dust-puffs').crop(box).resize(size, Image.Resampling.BOX)).astype(float)
    grey = source.max(axis=2) / 255

    return laid(np.clip(grey * 1.15 - 0.06, 0, 1), DUST, peak, np.clip(0.72 + grey * 0.36, 0, 1.08))


def day_shaft(width=74, height=190):
    # blue-white day down a hole in the dig's ceiling, straighter than the sun's own
    xs, ys = grid(width, height)
    down = ys / (height - 1)
    half = 9 + down * 15
    middle = 14 + down * 34
    across = np.clip((half - np.abs(xs - middle)) / (half * 0.6), 0, 1)

    return light(across * (1 - 0.45 * down) * np.clip(down * 12 + 0.3, 0, 1), DAY, 0.55)


NAMES = [
    *(f'halo-{kind}' for kind in ('torch', 'fire', 'lamp', 'lantern', 'candle', 'day')), *(f'pool-{kind}' for kind in ('torch', 'lamp', 'day')),
    'wash-torch', 'wash-lamp', 'shaft-a', 'shaft-b', 'shaft-short', 'shaft-day', 'dapple-a', 'dapple-b', 'motes-a', 'motes-b', 'glare',
    'sparkle', 'glint-row', 'water-wash', 'dust-strip', 'dust-wisp', 'dust-trickle', 'ring-0', 'ring-1', 'ring-2',
]


def build():
    out = {
        'halo-torch': light(round_glow(56, 56, 1.4), TORCH, 0.8), 'halo-fire': light(round_glow(72, 72, 1.4), FIRE, 0.8),
        'halo-lamp': light(round_glow(34, 34, 1.5), LAMP, 0.75), 'halo-lantern': lantern_glow(), 'halo-candle': light(round_glow(18, 18, 1.4), CANDLE, 0.7),
        'halo-day': light(round_glow(110, 80, 1.8), DAY, 0.5),
        'pool-torch': light(round_glow(76, 11, 1.2), TORCH, 0.75), 'pool-lamp': light(round_glow(44, 8, 1.2), LAMP, 0.7),
        'pool-day': light(round_glow(64, 10, 1.1), DAY, 0.7), 'wash-torch': light(round_glow(60, 74, 1.5), TORCH, 0.42),
        'wash-lamp': light(round_glow(44, 48, 1.5), LAMP, 0.38),
        'shaft-a': shaft(16, 176), 'shaft-b': shaft(26, 190), 'shaft-short': shaft(20, 96),
        'shaft-day': day_shaft(),
        'dapple-a': dapple('dapple-a', 64, 9, 13), 'dapple-b': dapple('dapple-b', 46, 8, 9),
        'motes-a': motes('motes-a', 72, 120, 34), 'motes-b': motes('motes-b', 100, 70, 30),
        'glare': light(round_glow(96, 96, 2.0), (255, 244, 214), 0.7), 'sparkle': sparkle(),
        'glint-row': light((grid(40, 3)[0] % 9 < 5) * round_glow(40, 3, 0.3), (255, 248, 220), 0.9),
        'water-wash': water_wash(),
        'dust-strip': dust(256, 24, 21, 0.5), 'dust-wisp': puff((132, 652, 742, 735), (88, 12), 0.5),
        'dust-trickle': puff((702, 50, 756, 318), (7, 34), 0.8),
    }
    out.update({f'ring-{i}': ring(i) for i in range(3)})

    return out


if __name__ == '__main__':
    made = build()
    halo = light(round_glow(40, 40, 1.4), TORCH, 0.7)
    if '--look' not in sys.argv:
        for name, image in made.items():
            path = art.GAME / FOLDER / 'fx' / f'{name}.png'
            path.parent.mkdir(parents=True, exist_ok=True)
            image.save(path, optimize=True)
        halo.save(art.GAME / FOLDER / 'glow-halo.png', optimize=True)

    contact([*made.items(), ('glow-halo', halo)], 'fx', 2, ground=(30, 44, 48))
