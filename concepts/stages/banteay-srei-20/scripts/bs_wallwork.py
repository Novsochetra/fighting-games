"""What breaks up a wall's body (`dress/`, set into it with a negative `where`), so no stretch of
plain courses larger than about three blocks reads flat:

    band-lotus, band-scroll   a carved band of lotus petals or leaf scrolls, 48 w
    false-door                a carved false door, its panel shut (the temple's own, never broken)
    false-window              a window of turned balusters
    crack-0..2                a crack running down the courses, roots coming out of it
    vine-0..2                 dry olive and gold vines hanging over a wall's lip
    soot-0..2                 soot streaks above a fire, smoke stains down a wall
    spout                     a stone drain spout with its dark wet stain under it
    moss-0..1                 lichen and moss in a joint
"""
import numpy as np
from PIL import Image

from bs_art import (AIR, contact, dithered_alpha, filled_holes, fold, guard, keyed, picture, pieces, resized, rimmed, save,
                    toward, trimmed)

OLIVE = [(70, 72, 34), (104, 98, 44), (150, 134, 60), (190, 160, 76)]
SOOT = (30, 22, 24)


def carved(index, width):
    found = pieces(keyed('bs-tile-blocks-carved'), join=4)[index][1]
    block = trimmed(resized(found, 16 / found.width))
    band = Image.new('RGBA', (width, block.height))
    for x in range(0, width, 16):
        band.alpha_composite(block, (x, 0))

    return guard(fold(rimmed(band, AIR['wall']['sun'], 1, 0.3), 32))


def false_door():
    door = filled_holes(keyed('bs-gate-east', box=(580, 300, 845, 612)), deep=(70, 34, 28), mouth=(96, 48, 36))

    return guard(fold(trimmed(resized(door, 30 / 265)), 32))


def false_window():
    window = filled_holes(keyed('bs-gate-east', box=(268, 388, 432, 562)))

    return guard(fold(trimmed(resized(window, 20 / 164)), 32))


def crack(seed, height=40):
    rng = np.random.default_rng(seed)
    values = np.zeros((height, 16, 4))
    x = 8
    for y in range(height):
        values[y, x, :3], values[y, x, 3] = (34, 22, 24), 255
        if x + 1 < 16:
            values[y, x + 1, :3], values[y, x + 1, 3] = (222, 150, 120), 150
        if rng.random() < 0.4:
            x = int(np.clip(x + rng.integers(-1, 2), 2, 13))

    for start in (height // 3, height // 2):
        roots(values, rng, start)

    return guard(fold(picture(values), 16))


def roots(values, rng, start):
    # thin dry roots coming out of the crack and hanging down the face
    height, width = values.shape[:2]
    column = int(np.nonzero(values[start, :, 3] == 255)[0][0])
    for _ in range(2):
        x = column
        for y in range(start, min(height, start + int(rng.integers(8, 16)))):
            values[y, x, :3], values[y, x, 3] = OLIVE[int(rng.integers(0, 3))], 255
            x = int(np.clip(x + rng.integers(-1, 2), 0, width - 1))


def vine(seed, length):
    rng = np.random.default_rng(seed)
    values = np.zeros((length, 12, 4))
    x = 6.0
    for y in range(length):
        x = float(np.clip(x + rng.normal(0, 0.45), 2, 9))
        values[y, int(x), :3], values[y, int(x), 3] = OLIVE[0], 255
        if rng.random() < 0.45:
            side = int(x) + (1 if rng.random() < 0.5 else -1)
            values[y, side, :3], values[y, side, 3] = OLIVE[1 + int(rng.integers(0, 3))], 255

    return guard(fold(picture(values), 8))


def soot(seed, width, height):
    # cover strongest at the foot (over the fire), thinning and spreading upward, dithered
    rng = np.random.default_rng(seed)
    ys, xs = np.mgrid[0:height, 0:width]
    up = 1 - ys / (height - 1)
    middle = width / 2 + rng.normal(0, 1)
    spread = 2 + up * width * 0.45
    cover = np.clip(1 - np.abs(xs - middle) / spread, 0, 1) ** 0.6 * (1 - up) ** 0.5 * 200
    colour = np.broadcast_to(np.array(SOOT, dtype=float), (height, width, 3))

    return dithered_alpha(picture(np.dstack([colour, cover])), levels=(0, 70, 130, 190))


def spout():
    values = np.zeros((34, 10, 4))
    values[0:4, 2:8, :3], values[0:4, 2:8, 3] = (176, 96, 76), 255
    values[0, 2:8, :3] = (236, 168, 128)
    values[3, 2:8, :3] = (70, 40, 36)
    stain = soot(5, 8, 30)
    out = picture(values)
    out.alpha_composite(stain.transpose(Image.Transpose.FLIP_TOP_BOTTOM), (1, 4))

    return guard(fold(out, 12))


def moss(seed):
    rng = np.random.default_rng(seed)
    values = np.zeros((6, 14, 4))
    for _ in range(18):
        y, x = int(rng.integers(1, 6)), int(rng.integers(0, 14))
        values[y, x, :3], values[y, x, 3] = OLIVE[int(rng.integers(0, 4))], 255

    return picture(values)


def build():
    out = {
        'band-lotus': carved(1, 48),
        'band-rosette': carved(3, 48),
        'false-door': false_door(),
        'false-window': false_window(),
        'spout': spout(),
    }
    out.update({f'crack-{i}': crack(i + 3, 32 + 8 * i) for i in range(3)})
    out.update({f'vine-{i}': vine(i + 1, 20 + 10 * i) for i in range(3)})
    out.update({f'soot-{i}': soot(i, 14 + 4 * i, 30 + 10 * i) for i in range(3)})
    out.update({f'moss-{i}': moss(i) for i in range(2)})

    return out


if __name__ == '__main__':
    made = build()
    for name, image in made.items():
        save(image, f'dress/{name}.png')
        print(name, image.size)

    contact(list(made.items()), 'wallwork.png', 4, colour=(176, 96, 76), columns=8)
