"""The naga's two hoods, a fan of seven stone heads each (`dress/moat-hood-great`, `dress/moat-hood-right`): every
head is a bud of three planes with a crest down its middle, the lit crown, the shade under it and the neck, so none
of them ever reads as a face. Each hood is drawn at its own size, from numbers of its own."""
from dataclasses import dataclass

import numpy as np

from bm_props_matter import grounded
from bm_scene_causeway_block import INK, Sheet, lay, outlined, stone
from bm_scene_causeway_green import moss, mossed

# the morning comes from the upper left, and a little from the front
SUN = np.array([-0.52, -0.62])
FRONT = 0.58


@dataclass
class Hood:
    size: tuple
    # (tip, root, half its width, how long its head is), the outer ones first, the middle one last
    heads: tuple
    # the body's spine and how thick it is at each point, from the throat down to where it is broken off
    spine: tuple
    thick: tuple
    # the slab it lies on and the post under that: left, top, wide, tall
    bed: tuple
    post: tuple
    # the first row of the break, and how far in from the end each row of it lies
    snaps: int
    broken: tuple
    # does the body turn to the right or to the left
    hand: int
    # pads of moss: from, to, row, how deep
    green: tuple = ()
    # the plates down its throats, every so many rows, and scales; a small one is too small for either
    plates: int = 0
    scaled: bool = False
    # how long a scale is and how deep
    scale: tuple = (6, 3)


GREAT = Hood(
    (68, 81),
    (
        ((2, 25), (23, 42), 4.4, 12), ((55, 25), (32, 42), 4.4, 12), ((7, 16), (24, 41), 4.8, 13), ((50, 16), (31, 41), 4.8, 13),
        ((15, 8), (26, 40), 5.0, 14), ((42, 8), (30, 40), 5.0, 14), ((28, 1), (28, 40), 6.6, 17),
    ),
    ((28, 41), (26, 45), (27, 48), (33, 51), (43, 53), (64, 54)), (6.4, 7.2, 7.4, 7.0, 6.2, 4.8),
    (23, 59, 39, 9), (32, 68, 13, 13), 46, (13, 13, 13, 9, 9, 9, 7, 7, 7, 7, 10, 10, 10, 5, 5, 5, 3, 3, 3, 6, 6, 6), 1,
    ((44, 54, 47, 4), (39, 47, 59, 6)), 5, True,
)

RIGHT = Hood(
    (52, 58),
    (
        ((11, 15), (26, 29), 4.0, 10), ((47, 15), (33, 29), 4.0, 10), ((18, 6), (27, 28), 4.4, 11), ((40, 6), (32, 28), 4.4, 11),
        ((29, 1), (29, 28), 5.4, 13),
    ),
    ((29, 30), (31, 33), (30, 36), (24, 38), (16, 38), (2, 39)), (4.8, 5.4, 5.6, 5.2, 4.6, 3.8),
    (5, 43, 31, 7), (20, 50, 9, 8), 32, (8, 8, 8, 5, 5, 5, 3, 3, 3, 4, 4, 4, 1, 1, 1, 2, 2, 2), -1,
    ((17, 24, 34, 3), (10, 17, 43, 4)),
)


def across_of(tip, root, spots):
    """Where each spot lies on a line: how far from the tip along it, and how far off it to the sun's side."""
    axis = np.subtract(root, tip).astype(float)
    axis /= np.hypot(*axis)
    side = np.array([-axis[1], axis[0]])
    if side @ SUN < 0:
        side = -side

    off = spots - np.array(tip)

    return off @ axis, off @ side, float(side @ SUN), float(-axis @ SUN)


def head(sheet, tip, root, half, long, plates=0):
    """One of them with its neck, from its tip down to the root of the fan."""
    rows, columns = np.mgrid[0:sheet.tone.shape[0], 0:sheet.tone.shape[1]]
    down, off, turned, up = across_of(tip, root, np.stack([columns, rows], -1).astype(float))
    whole = float(np.hypot(*np.subtract(root, tip)))
    wide = np.interp(down, (-0.5, long * 0.16, long * 0.46, long * 0.72, long, whole), (0.4, half * 0.56, half, half * 0.92, half * 0.62, half * 0.36))
    inside = (down >= -0.5) & (down <= whole) & (np.abs(off) <= wide)
    share = np.clip(off / np.maximum(wide, 0.5), -1, 1)
    light = turned * share * 1.05 + FRONT * np.sqrt(1 - share ** 2)

    # the brow comes down to a point in the middle, as a bud's outer leaf does
    brow = down - long * (0.78 - 0.16 * np.abs(share))
    crown = brow < 0
    tone = np.where(crown, 3.3 + light * 2.6 + up * 0.5, 2.0 + light * 2.5)
    tone = np.where(~crown & (brow < 2.4), 1.6, tone)
    crest = crown & (np.abs(off) < 0.5) & (down > 1.5)
    tone = np.where(crest, 6, tone)
    if plates:
        # the plates down a throat, seen on its lit half only
        tone = np.where((down > long + 1) & (np.floor(down).astype(int) % plates == 0) & (np.abs(share) < 0.6), tone - 1, tone)

    tone = np.where(crown & (off < -0.5) & (off >= -1.5) & (down > 2.5), np.minimum(tone, 3.6), tone)
    paint(sheet, inside, tone)
    edge(sheet, inside)

    return inside


def paint(sheet, mask, tone):
    sheet.tone[mask] = np.clip(tone, 1.4, 6.4)[mask].round()
    sheet.ink[mask] = INK['stone']


def edge(sheet, mask):
    """A dark gap on its far side, where the next one lies behind it."""
    shade = np.zeros(mask.shape, bool)
    shade[:, 1:] |= mask[:, :-1]
    shade[:, :-1] |= mask[:, 1:]
    behind = shade & ~mask & sheet.solid
    sheet.tone[behind] = 0.4


def body(sheet, hood):
    """The coil the fan stands on: a thick round body in rows of scales, its back in the sun."""
    spine = np.array(hood.spine, float)
    lengths = np.r_[0, np.cumsum(np.hypot(*np.diff(spine, axis=0).T))]
    run = np.arange(0, lengths[-1], 0.25)
    line = np.stack([np.interp(run, lengths, spine[:, i]) for i in (0, 1)], -1)
    thick = np.interp(run, lengths, hood.thick)
    ways = np.gradient(line, axis=0)

    rows, columns = np.mgrid[0:sheet.tone.shape[0], 0:sheet.tone.shape[1]]
    far = np.hypot(columns[..., None] - line[:, 0], rows[..., None] - line[:, 1])
    at = far.argmin(-1)
    inside = far.min(-1) <= thick[at]
    normal = np.stack([-ways[at][..., 1], ways[at][..., 0]], -1)
    normal /= np.hypot(normal[..., 0], normal[..., 1])[..., None]
    off = (columns - line[at][..., 0]) * normal[..., 0] + (rows - line[at][..., 1]) * normal[..., 1]

    share = np.clip(off / thick[at], -1, 1)
    light = (normal @ SUN) * share + FRONT * np.sqrt(1 - share ** 2)
    tone = 1.7 + light * 4.0

    deep = np.floor(off * hood.hand + 60).astype(int)
    long, tall = hood.scale
    along = np.floor(run[at] + deep // tall % 2 * (long // 2)).astype(int) % long
    # the hem of a scale is a small bow, its back worn bright
    low, middle = deep % tall, np.abs(along - long // 2) < long // 2 - 1
    hem = ((low == tall - 1) & middle) | ((low == tall - 2) & ~middle & (along > 0))
    worn = sheet.patch > 0.75
    if hood.scaled:
        tone += np.where(hem & ~worn, -1.1, np.where((low == 0) & (along == long // 2), 0.6, 0))

    paint(sheet, inside, tone)
    edge(sheet, inside)


def slab(sheet, hood):
    """The moulded slab it lies on, and its post."""
    left, top, wide, tall = hood.bed
    stone(sheet, (left, top, wide + 1, tall), 3.6, chips=1, alone=True)
    lay(sheet, np.full((1, wide), 6.0), (left, top), 'stone')
    lay(sheet, np.full((1, wide), 4.8), (left, top + 1), 'stone')
    lay(sheet, np.full((1, wide), 1.6), (left, top + tall - 4), 'stone')
    lay(sheet, np.full((1, wide - 2), 4.4), (left + 1, top + tall - 3), 'stone')
    x, row, broad, deep = hood.post
    stone(sheet, (x + 1, row, broad - 1, deep - 3), 3.6, chips=0, alone=True)
    lay(sheet, np.full((2, broad - 2), 0.9), (x + 1, row), 'stone')
    stone(sheet, (x - 1, row + deep - 5, broad + 3, 5), 4.0, chips=0, alone=True)


def snapped(sheet, hood):
    """Its broken end, course by course: raw stone in blocks of three rows, never a slope of single pixels."""
    solid = sheet.solid
    across = np.flatnonzero(solid[hood.snaps:hood.snaps + len(hood.broken)].any(0))
    end = across[-1] if hood.hand > 0 else across[0]
    for row, lost in enumerate(hood.broken, hood.snaps):
        cut = end - lost if hood.hand > 0 else end + lost
        beyond = np.arange(solid.shape[1]) * hood.hand > cut * hood.hand
        if not (solid[row] & ~beyond).any():
            continue

        sheet.tone[row, beyond] = np.nan
        for step, tone in enumerate((4.6, 3.4)):
            x = cut - step * hood.hand
            if solid[row, x]:
                sheet.tone[row, x], sheet.ink[row, x] = tone, INK['odd_stone']


def lone(solid):
    """A pixel that hangs on by one side only: the tip of a bud keeps two."""
    held = np.pad(solid, 1).astype(int)

    return solid & (held[:-2, 1:-1] + held[2:, 1:-1] + held[1:-1, :-2] + held[1:-1, 2:] < 2)


def hood_of(hood):
    sheet = Sheet(*hood.size, 47)
    for tip, root, half, long in hood.heads:
        head(sheet, tip, root, half, long, hood.plates)

    slab(sheet, hood)
    body(sheet, hood)
    snapped(sheet, hood)
    mossed(sheet, (0, hood.spine[1][1], hood.size[0], hood.size[1]), 0.95)
    for left, right, row, deep in hood.green:
        moss(sheet, left, right, row, deep)

    sheet.tone[lone(sheet.solid)] = np.nan

    return grounded(outlined(sheet.painted()), 'moat')


HOODS = {'great': GREAT, 'right': RIGHT}

if __name__ == '__main__':
    import sys
    pictures = [hood_of(one) for one in HOODS.values()]
    for name, picture in zip(HOODS, pictures):
        picture.save(f'{sys.argv[1]}/hood-{name}.png')
