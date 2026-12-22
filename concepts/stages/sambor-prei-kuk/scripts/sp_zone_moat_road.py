"""The slipped quay on the road in from the raft:

    dress/mo-quay-arch.png   a low brick arch through it, the day lit on the water at its far end
    dress/mo-coping-fallen.png   the coping stone that broke out of it, tipped into the dip

    python3 sp_zone_moat_road.py
"""
import numpy as np
from scipy import ndimage

from sp_zone_moat_arches import barrel, voussoirs
from sp_zone_moat_lib import WATER, arch_mask, own_palette, rgb, save
from sp_zone_moat_quay import mossed

WIDE, TALL = 48, 37
SPRING, CROWN = 22, 6
SIDES = (6, 42)
# the water seen through it: rows from its far edge down, brightest where the sky lies on it
DAY = [(3, '#cfe0c0'), (7, '#9ac0a8'), (12, '#6a9a8a'), (99, '#4a7a70')]


def quay_arch():
    values = np.zeros((TALL, WIDE, 4))
    opening = arch_mask(WIDE, TALL, SPRING, CROWN, SIDES)
    ring = ndimage.binary_dilation(opening, iterations=5)
    values[ring] = (*rgb('#733c34'), 255)

    middle = sum(SIDES) / 2
    voussoirs(values, opening, middle, SPRING)
    jambs(values, ring & ~opening)

    # its far end, seen from a little to the left, the vault's courses running back to it
    far = arch_mask(WIDE, TALL, SPRING + 3, CROWN + 7, (SIDES[0] + 3, SIDES[1] - 10)) & opening
    barrel(values, opening, far, middle, SPRING)
    beyond(values, far)
    thrown_light(values, opening & ~far)
    outflow(values, opening)
    mossed(values, 5, 7, (0, 14))

    return values


def jambs(values, ring):
    """square bricks under the spring, the right side in the shade"""
    for top in range(SPRING, TALL, 6):
        rows = slice(top, min(TALL, top + 6))
        for sides, tones in ((slice(0, SIDES[0]), ('#9c4f3d', '#733c34')), (slice(SIDES[1], WIDE), ('#5c302f', '#3a2a30'))):
            part = values[rows, sides]
            solid = ring[rows, sides]
            part[solid, :3] = rgb(tones[1])
            part[:1][solid[:1], :3] = rgb(tones[0])
            part[5:][solid[5:], :3] = rgb('#1b2431')


def beyond(values, far):
    """a strip of the far bank's leaves, then the water with the sky on it, its glints short and uneven"""
    rng = np.random.default_rng(4)
    rows, columns = np.nonzero(far)
    top, left, right = rows.min(), columns.min(), columns.max()
    shore = top + 7
    for y, x in zip(rows, columns):
        down = y - shore
        if down < 0:
            # round crowns side by side, each lit on its upper left
            crown = np.hypot((x - left) % 7 - 3, (y - top - (x - left) // 7 % 2 - 5) * 0.9)
            lit = (x - left) % 7 + (y - top) < 7
            tone = '#cfe0c0' if crown > 4 and y < top + 4 else '#7c9468' if lit else '#4f6a54'
        else:
            tone = next(name for to, name in DAY if down < to + (x // 5 * 3) % 3 - 1)

        values[y, x, :3] = rgb(tone)

    for _ in range(9):
        y, x, long = int(rng.integers(shore + 2, TALL - 3)), int(rng.integers(left, right - 4)), int(rng.integers(2, 7))
        run = slice(x, x + long)
        values[y, run, :3][far[y, run]] = rgb(WATER[7] if rng.random() < 0.6 else WATER[2])

    for x, y, tone in SEEN_THROUGH:
        values[shore + y, left + x, :3] = rgb(tone)


# a lotus bud on its stem and a leaning reed, dark against the day: (x, y, tone) from the far shore's left end
STEM, BUD = '#2a4c48', '#3a4a34'
SEEN_THROUGH = [
    *((5, y, STEM) for y in range(0, 6)), *((x, y, BUD) for y in (-3, -2, -1) for x in (4, 5, 6)), (5, -4, BUD),
    *((x, 6, STEM) for x in (2, 3, 4, 5, 6)),
    (17, 7, STEM), (17, 6, STEM), (17, 5, STEM), (17, 4, STEM), (18, 3, STEM), (18, 2, STEM), (18, 1, STEM),
    (19, 0, STEM), (19, -1, STEM), (15, 4, STEM), (16, 5, STEM), (14, 3, STEM),
]


def thrown_light(values, vault):
    """the day off the water in broken lines along the vault, brightest near its far end"""
    rng = np.random.default_rng(8)
    spots = np.argwhere(vault)
    for y, x in spots[rng.choice(len(spots), 26, replace=False)]:
        run = slice(x, min(WIDE, x + int(rng.integers(2, 5))))
        values[y, run, :3][vault[y, run]] = rgb('#3a6a68' if x < SIDES[1] - 6 else '#2a4c58')


def outflow(values, opening):
    """the moat stands in it to the near edge: its last rows are water across the whole opening"""
    rng = np.random.default_rng(2)
    for y in range(TALL - 6, TALL):
        row = opening[y]
        values[y, row, :3] = rgb(WATER[3] if y < TALL - 3 else WATER[2])
        for _ in range(3):
            x, long = int(rng.integers(SIDES[0], SIDES[1] - 5)), int(rng.integers(2, 7))
            values[y, x:x + long, :3] = rgb(WATER[6] if y == TALL - 6 else WATER[5] if rng.random() < 0.5 else WATER[1])

        if y == TALL - 6:
            values[y, row, :3] = np.where(rng.random((row.sum(), 1)) < 0.7, rgb(WATER[6]), rgb(WATER[4]))


STONE = {'light': '#e6dba6', 'top': '#cdc28e', 'mid': '#918c69', 'face': '#756c66', 'shade': '#4d5a5c', 'foot': '#1b2431'}


def coping_fallen():
    """24 long, one end up on the step it slid from, its break raw and pale"""
    values = np.zeros((16, 27, 4))
    for x in range(25):
        top = 1 + x * 8 // 24
        if x > 22:
            top += (x - 22) * 2

        for y in range(top, min(16, top + 7)):
            part = 'light' if y == top else 'top' if y == top + 1 else 'mid' if y == top + 2 else 'face' if x < 17 else 'shade'
            values[y, x] = (*rgb(STONE['foot' if y == top + 6 else part]), 255)

    for y, x in ((3, 3), (4, 7), (5, 11), (6, 8), (8, 16), (7, 13), (9, 20)):
        values[y, x:x + 2, :3] = rgb(STONE['face'])

    # two chips that broke off it
    for x, y in ((24, 14), (2, 14)):
        values[y:y + 2, x:x + 3] = (*rgb(STONE['face']), 255)
        values[y, x:x + 2, :3] = rgb(STONE['light'])

    mossed(values, 6, 6, (0, 12))

    return values


if __name__ == '__main__':
    PALETTE = own_palette([*WATER, *STONE.values(), '#afc4a0', '#7c9468', '#4f6a54', '#2a4c48', '#3a4a34'])
    save(quay_arch(), 'mo-quay-arch', PALETTE)
    save(coping_fallen(), 'mo-coping-fallen', PALETTE)
