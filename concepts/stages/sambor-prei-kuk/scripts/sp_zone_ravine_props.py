"""What the raiders hold the Ravine's tower up with (`topples/sp-ravine-fork.png`, `sp-ravine-strut.png`): a whole
forked trunk set nearly upright, a log in its crotch against the brick, and a short strut that rakes in low
across it. Each as three frames: standing, its foot kicked out, and down in two pieces. The numbers are in
sambor-prei-kuk-topples.js.

    python3 sp_zone_ravine_props.py
"""
import math

import numpy as np

from sp_art import save
from sp_layers_west_kit import folded, image

FOLDER = 'backdrops/sambor-prei-kuk/topples'
# across a trunk, from its sunlit side to its shaded one: the bark, and where it is off
BARK = [(214, 182, 134), (178, 142, 100), (144, 110, 80), (112, 86, 66), (84, 70, 62), (58, 60, 62)]
BARE = [(244, 220, 170), (224, 192, 138), (196, 158, 108), (160, 124, 86), (116, 94, 72), (72, 70, 68)]
EDGE, ROPE = (36, 40, 46), [(232, 204, 148), (190, 154, 104), (108, 86, 66)]
STONE = [(206, 146, 100), (168, 106, 74), (118, 78, 64), (50, 62, 70)]
FORK, STRUT = ((132, 134), (74, 129)), ((124, 80), (80, 75))


def dot(values, x, y, tone):
    x, y = round(x), round(y)
    if 0 <= y < values.shape[0] and 0 <= x < values.shape[1]:
        values[y, x] = (*tone, 255)


def pole(values, ends, thick, seed, bare=()):
    """a round trunk from its foot to its head, `thick` its two widths, lined, `bare` the shares without bark"""
    (x0, y0), (x1, y1) = ends
    long = math.hypot(x1 - x0, y1 - y0)
    along = (x1 - x0) / long, (y1 - y0) / long
    # its first side is the one that looks up and left, at the sun
    across = (-along[1], along[0])
    across = across if across[0] + across[1] * 1.4 < 0 else (-across[0], -across[1])
    across = (-across[0], -across[1])
    furrows = np.random.default_rng(seed).random((int(long) // 5 + 5, 14))
    for y in range(values.shape[0]):
        for x in range(values.shape[1]):
            dx, dy = x - x0, y - y0
            u = dx * along[0] + dy * along[1]
            if not 0 <= u <= long:
                continue

            half = (thick[0] + (thick[1] - thick[0]) * u / long) / 2
            v = dx * across[0] + dy * across[1] + half
            if -1 <= v < 0 or 2 * half <= v < 2 * half + 1:
                dot(values, x, y, EDGE)
            elif 0 <= v < 2 * half:
                share = v / (2 * half)
                furrow = furrows[int(u + v * 1.5) // 5, int(v)]
                step = share * 6 + (1 if furrow > 0.76 else -0.8 if furrow < 0.2 else 0)
                peeled = any(low < u / long + share * 0.08 < high for low, high in bare) or u < 2 or u > long - 2
                dot(values, x, y, (BARE if peeled else BARK)[int(np.clip(step, 0, 5))])


def log_end(values, x, y, size=4.6):
    """a sawn log seen on its end, its rings"""
    for row in range(-6, 7):
        for column in range(-6, 7):
            away = math.hypot(column, row)
            if away <= size + 1:
                ring = 1 if int(away) % 2 else 2
                tone = EDGE if away > size else BARE[min(5, ring + (column + row > 2) + (away > size - 1.2))]
                dot(values, x + column, y + row, tone)


def lashed(values, ends, at, turns):
    (x0, y0), (x1, y1) = ends
    long = math.hypot(x1 - x0, y1 - y0)
    along = (x1 - x0) / long, (y1 - y0) / long
    for turn in range(turns):
        for step in np.arange(-5.5, 6, 0.5):
            u = at + turn + step * 0.3
            tone = ROPE[2 if turn % 3 == 2 else 1 if step > 1 or step < -4.5 else 0]
            dot(values, x0 + along[0] * u - along[1] * step, y0 + along[1] * u + along[0] * step, tone)


def footing(values, x, y, wide=22):
    """the flat stones packed round its foot"""
    for left, long, tall in ((-wide // 2, 9, 5), (wide // 2 - 10, 11, 4), (-wide // 2 + 8, 7, 3)):
        for column in range(long):
            for up in range(tall - (column in (0, long - 1))):
                tone = STONE[0 if up == tall - 1 - (column in (0, long - 1)) and column < long - 2 else 2 if up == 0 or column > long - 3 else 1]
                dot(values, x + left + column, y - up, tone)

            dot(values, x + left + column, y + 1, STONE[3])


def forked(values, foot, head, seed=3):
    """the trunk up to its crotch and its two limbs over it, the log lying in them"""
    (x0, y0), (x1, y1) = foot, head
    long = math.hypot(x1 - x0, y1 - y0)
    along = (x1 - x0) / long, (y1 - y0) / long
    side = -along[1], along[0]
    limb = [(x1 + along[0] * up + side[0] * out, y1 + along[1] * up + side[1] * out) for up, out in ((13, 10), (11, -8))]
    pole(values, (head, limb[0]), (7, 4), seed + 1)
    pole(values, (head, limb[1]), (7, 4), seed + 2, bare=((0.7, 1),))
    pole(values, (foot, (x1 + along[0] * 3, y1 + along[1] * 3)), (10, 9), seed, bare=((0.3, 0.42), (0.7, 0.76)))

    return x1 + along[0] * 9 + side[0], y1 + along[1] * 9 + side[1]


def fork_frames():
    (wide, tall), (x, y) = FORK
    out = [np.zeros((tall, wide, 4)) for _ in range(3)]
    crotch = forked(out[0], (x, y - 2), (x - 32, y - 106))
    log_end(out[0], *crotch)
    lashed(out[0], ((x, y - 2), (x - 32, y - 106)), 98, 8)
    footing(out[0], x, y)

    forked(out[1], (x + 14, y - 4), (x - 36, y - 96))
    footing(out[1], x, y)

    # broken over a stone: the long end, and the fork beside it
    pole(out[2], ((x + 54, y - 5), (x, y - 6)), (9, 10), 3, bare=((0.3, 0.42),))
    forked(out[2], (x + 12, y - 9), (x - 22, y - 8), seed=8)
    log_end(out[2], x + 34, y - 14, 4.2)
    footing(out[2], x, y)

    return out


def strut_frames():
    (wide, tall), (x, y) = STRUT
    out = [np.zeros((tall, wide, 4)) for _ in range(3)]
    ends = (x, y - 3), (x - 66, y - 63)

    # the board it bears on, flat to the brick
    pole(out[0], ((x - 68, y - 54), (x - 66, y - 71)), (4, 4), 4, bare=((0, 1),))
    pole(out[0], ends, (6, 6), 5, bare=((0.12, 0.3), (0.62, 0.7)))
    lashed(out[0], ends, 80, 5)
    footing(out[0], x + 1, y, 18)

    pole(out[1], ((x + 12, y - 4), (x - 70, y - 30)), (6, 6), 5, bare=((0.12, 0.3), (0.62, 0.7)))
    footing(out[1], x + 1, y, 18)
    pole(out[2], ((x + 24, y - 4), (x - 20, y - 5)), (6, 6), 5, bare=((0.12, 0.3),))
    pole(out[2], ((x - 14, y - 9), (x - 46, y - 4)), (6, 6), 7, bare=((0.8, 1),))
    footing(out[2], x + 1, y, 18)

    return out


def strips():
    return {name: image(np.concatenate(frames, axis=1)) for name, frames in (('fork', fork_frames()), ('strut', strut_frames()))}


if __name__ == '__main__':
    for name, strip in strips().items():
        save(folded(strip, 16), f'{FOLDER}/sp-ravine-{name}.png', 16)
        print(name, strip.size)
