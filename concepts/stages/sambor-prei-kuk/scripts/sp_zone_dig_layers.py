"""The Dig's far layers pushed back behind its earth: the pictures of sp_layers_east_dig.py, their values
lowered and their darks turned to the blue-teal of the shade, so the near masses stand in front; the
store at the back gets a crumbled crown with roots over it, and its four piers are laid again brick by brick
(sp_zone_dig_piers.py). The light wells, whose brick goes on up into
the rides' shafts, are sp_ride_wells.py's, which uses the tones and the ragged foot here.

back-dig-deep, dig-far-deep, dig-mid-deep

Run after sp_layers_east_dig.py, and sp_ride_wells.py after it: ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_dig_layers.py
"""

import os

import numpy as np
from PIL import Image

from sp_layers_east import hazed, toned
from sp_layers_east_dig import ROOTS, SHADE
from sp_layers_east_plants import strands
from sp_zone_dig_piers import SHOWN, block_pier, heap_pier, hoist_pier

HERE = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(HERE, '../../../../apps/web/games/steel-and-dust-2/assets/backdrops/sambor-prei-kuk')

TEAL = np.array([16, 28, 36], float)
ROOT = [(30, 36, 36), (62, 64, 56), (100, 100, 82)]


def load(name):
    return np.asarray(Image.open(os.path.join(ART, f'{name}.png')).convert('RGBA')).astype(float)


def save(values, name):
    Image.fromarray(np.clip(values, 0, 255).round().astype(np.uint8), 'RGBA').save(
        os.path.join(ART, f'{name}.png'), optimize=True
    )
    print(name, values.shape[1], 'x', values.shape[0])


def deepened(values, scale, cool):
    """Lower in value, the darks drawn toward the shade's teal; lamps (warm and bright) mostly kept."""
    rgb = values[..., :3]
    light = rgb @ np.array([0.3, 0.59, 0.11])
    dark = np.clip(1 - light / 150, 0, 1)[..., None]
    out = rgb * scale
    out = out * (1 - cool * dark) + TEAL * cool * dark
    lamp = ((rgb[..., 0] > rgb[..., 2] + 50) & (light > 120))[..., None]
    out = np.where(lamp, rgb * 0.92, out)

    return np.dstack([out, values[..., 3]])


def strand(values, x, top, length, random):
    """A root over an edge: three tones, lit on its left, wandering a little as it hangs, one dark pixel at its tip."""
    height, width = values.shape[:2]
    for i in range(length):
        x += random.choice([-1, 0, 0, 0, 1]) if i > 2 else 0
        y = top + i
        if 0 <= y < height and 1 <= x < width - 1:
            thin = int(i > length * 0.55) + int(i > length - 6)
            for aside, tone in ((-1, 2), (0, 1), (1, 0))[thin:]:
                values[y, x + aside, :3], values[y, x + aside, 3] = ROOT[tone], 255

    return x


def crumble(width, random):
    """How many rows of a wall's top are gone, brick by brick: it goes down in steps of 4 to a breach and up again."""
    out, now = [], 8
    while len(out) < width:
        now = int(np.clip(now + random.choice([-8, -4, -4, 0, 4, 4, 8]), 0, 24))
        out.extend([now] * int(random.integers(5, 13)))

    return np.array(out[:width])


def broken_crown(values, span, top, random):
    """The store's wall no longer ends in a ruled line at `top`: it crumbles down in steps, each broken end lit, its
    black boards a tone up so that the day goes over them, and roots hang from it."""
    left, right = span
    lost = crumble(right - left, random)
    own = values[top - 2, left:right, 3] == 0
    for x in np.flatnonzero(own) + left:
        first = top + lost[x - left]
        values[top:first, x, 3] = 0
        rows = np.arange(first, top + 58)
        share = np.clip(1 - (rows - top) / 58, 0, 1)[:, None]
        dark = np.clip(1 - values[rows, x, :3].max(axis=1, keepdims=True) / 90, 0, 1)
        values[rows, x, :3] += np.array([17, 21, 24]) * share * dark
        values[first:first + 2, x, :3] = values[first:first + 2, x, :3] * 1.15 + np.array([[26, 26, 24], [10, 11, 11]])

    for _ in range(11):
        x = int(random.choice(np.flatnonzero(own))) + left
        strand(values, x, top + int(lost[x - left]) - 1, int(random.integers(9, 40)), random)


def hung(wide, long, seed):
    """One of the middle layer's bunches of roots, in its own tones there."""
    bunch = hazed(toned(strands(wide, long, seed, ROOTS), 0.7), SHADE, 0.16)

    return deepened(np.asarray(bunch).astype(float), 0.74, 0.3)


# where the piers' pictures start; the ruled ones they take the place of stood 3 in from there
PIERS = ((heap_pier(), 52), (block_pier(34, 5), 190), (hoist_pier(), 436), (block_pier(40, 8), 616))


def laid_over(values, piece, x):
    view = values[:piece.shape[0], x:x + piece.shape[1]]
    view[:] = np.where(piece[..., 3:] > 0, piece, view)


def pier_by_pier(values):
    for pier, x in PIERS:
        values[:SHOWN, x + 3:x + pier.shape[1] - 3, 3] = 0
        laid_over(values, pier[-SHOWN:], x)

    # the roots that hang in front of the last two
    laid_over(values, hung(18, 114, 42), 470)
    laid_over(values, hung(30, 94, 43), 640)


# the boards the store's lamp hangs on, by the raiders' fire on the road before them: (left column, its width, its top row),
# the row of the floor they stand on, the two battens over them, and what of the old post stays, the lamp in its cage
BOARDS, STAND = ((412, 6, 109), (419, 7, 106), (427, 5, 110)), 202
BATTENS, CAGE = (152, 188), (slice(112, 146), slice(416, 428))
PLANK = [(18, 26, 32), (44, 40, 38), (56, 48, 43), (68, 57, 48), (88, 73, 57)]


def store_arches(values):
    """The two arches in the store's wall held only black: a step of the shade's own teal, and their baskets show."""
    view = values[144:186, 236:412]
    dark = np.clip(1 - view[..., :3].max(axis=2, keepdims=True) / 60, 0, 1) * (view[..., 3:] > 0)
    view[..., :3] += np.array([20, 27, 30]) * dark


def boarded(values, random):
    """Three sawn boards nailed to two battens, each with a lit edge and its own broken ends: the painted post there was
    all upright streaks, which the fire's light turned to cloth."""
    old = values.copy()
    place = slice(BOARDS[1][2], STAND), slice(411, 433)
    values[place][old[place][..., 3] > 0] = (*PLANK[0], 255)
    for left, wide, top in BOARDS:
        ends = random.integers(0, 3, wide)
        for i in range(wide):
            tone = 4 if i == 0 else 1 if i == wide - 1 else 3 if i < 3 else 2
            values[top + int(ends[i]):STAND, left + i] = (*PLANK[tone], 255)

        for row in random.integers(top + 6, STAND - 12, 5):
            values[row:row + int(random.integers(4, 10)), left + int(random.integers(2, wide - 1)), :3] = PLANK[1]

    for top in BATTENS:
        for row, tone in enumerate((4, 3, 3, 2, 0)):
            values[top + row, place[1]] = (*PLANK[tone], 255)

        for left, wide, _ in BOARDS:
            values[top + 2, left + wide // 2, :3] = PLANK[0]

    # the lamp and the dark of its cage, and the roots that came down over the old post
    lamp = np.zeros(values.shape[:2], bool)
    lamp[CAGE] = old[CAGE][..., 0] > 100
    lamp[1:-1, 1:-1] |= lamp[:-2, 1:-1] | lamp[2:, 1:-1] | lamp[1:-1, :-2] | lamp[1:-1, 2:]
    for tone in ROOT[1:]:
        lamp[place] |= (old[place][..., :3] == tone).all(axis=2)

    values[lamp] = old[lamp]


# the timber that leaned from the far beam to its post: where its middle starts (column, row) and ends; and the store's
# boards behind its foot: the rows and columns they were hidden in, up to the post
LEANING, HIDDEN = ((332, 69), (374, 122)), (slice(104, 125), slice(356, 372))


def unbraced(values):
    """It crossed the one calm thing there, the day in the far shaft (sp_zone_dig_far_shaft.py). The boards behind its foot
    are laid on from the ones beside them."""
    (x0, y0), (x1, y1) = LEANING
    rows, columns = HIDDEN
    for y in range(y0 + 2, rows.start):
        x = round(x0 + (x1 - x0) * (y - y0) / (y1 - y0))
        values[y, x - 5:min(x + 6, columns.stop)] = 0

    values[HIDDEN] = values[rows, columns.start - 1:2 * columns.start - columns.stop - 1:-1]


def ragged_foot(values, random):
    """The wells' brick no longer ends in square notches: each column ends at its own depth and fades out."""
    height = values.shape[0]
    alpha = values[..., 3]
    last = height - 1 - np.argmax(alpha[::-1] > 0, axis=0)
    walk = np.cumsum(random.integers(-2, 3, values.shape[1]))
    walk = (walk - np.convolve(walk, np.ones(9) / 9, 'same')).round().astype(int)
    for x in np.flatnonzero((alpha > 0).any(axis=0)):
        end = int(np.clip(last[x] - 10 + walk[x], 40, height))
        rows = np.arange(end - 18, height)
        share = np.clip((rows - (end - 18)) / 18, 0, 1)[:, None]
        values[rows, x, :3] = values[rows, x, :3] * (1 - 0.7 * share) + TEAL * 0.7 * share
        values[end:, x, 3] = 0


def main():
    random = np.random.default_rng(22)
    save(deepened(load('back-dig'), 0.66, 0.4), 'back-dig-deep')
    save(deepened(load('dig-far'), 0.66, 0.4), 'dig-far-deep')

    mid = deepened(load('dig-mid'), 0.74, 0.3)
    broken_crown(mid, (228, 432), 106, random)
    pier_by_pier(mid)
    store_arches(mid)
    boarded(mid, random)
    unbraced(mid)
    save(mid, 'dig-mid-deep')


if __name__ == '__main__':
    main()
