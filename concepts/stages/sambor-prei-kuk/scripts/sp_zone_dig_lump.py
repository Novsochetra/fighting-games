"""The lump that drops from the old footing: the crack round it over the footing's own courses (dress/dig-lump-seam) and
the lump as it falls (dress/dig-lump). The notch it leaves is sp_zone_dig_scar.py's.

Run after sp_zone_dig_pieces.py: ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_dig_lump.py
"""

import numpy as np

from sp_lamp_glow import lit
from sp_zone_dig_draw import SHADE, fill, save, walk

LUMP = (22, 30)
# where it sits: its left column in the zone and its top row on the screen, and the zone's own left on the road
AT, ZONE = (657, 106), 7512
# what lights it, as the zone's lights have them: (x, y, reach, floor row), the brazier and the fire on the ledge
LAMPS = ((704, 154, 68, 176), (700, 108, 60, 120))
# the footing's last course, its two joints, and its tones in that light
COURSE, JOINTS = slice(11, 17), [12, 24]
BRICK = [(98, 62, 42), (124, 80, 50), (148, 96, 58), (184, 118, 70)]
MORTAR = (46, 36, 32)


def lump_shape():
    """The lump's outline, stepped along the joints of 7-row courses: True inside."""
    height, width = LUMP
    sides = [(9, 24), (3, 28), (0, 25), (4, 30)]
    shape = np.zeros((height, width), bool)
    for y in range(height):
        left, right = sides[min(y // 6, len(sides) - 1)]
        shape[y, left:right] = True

    return shape


def edge_of(shape):
    inner = np.pad(shape, 1)
    whole = inner[:-2, 1:-1] & inner[2:, 1:-1] & inner[1:-1, :-2] & inner[1:-1, 2:]

    return shape & ~whole


def lump_seam(random):
    """A crack that opens and closes on its way round, not a line drawn round it."""
    shape = lump_shape()
    canvas = np.zeros((*LUMP, 4))
    line = edge_of(shape)
    line[-1] = False
    shut = np.repeat(random.random((LUMP[0] // 2 + 1, LUMP[1] // 3 + 1)) < 0.3, 2, axis=0)[:LUMP[0]]
    line &= ~np.repeat(shut, 3, axis=1)[:, :LUMP[1]]
    canvas[line] = (*(SHADE * 0.8), 255)
    # its lower lips catch the fire from under it, here and there
    for y, x in np.argwhere(line):
        if y + 1 < LUMP[0] and not line[y + 1, x] and random.random() < 0.45:
            canvas[y + 1, x] = (128, 86, 62, 150)

    for y, x, long in ((0, 12, 4), (8, 1, 3)):
        for i in range(long):
            canvas[y + i, x + i // 2] = (*(SHADE * 0.8), 255)

    return canvas


def wall_there():
    """The stones of the old footing where the lump sits, in the light the zone's lamps throw on them, so that nothing
    of it but its place changes as it comes loose."""
    earth = fill()
    rows = (AT[1] + np.arange(LUMP[0])) % earth.shape[0]
    columns = (ZONE + AT[0] + np.arange(LUMP[1])) % earth.shape[1]
    stones = earth[np.ix_(rows, columns)]
    for lamp in LAMPS:
        stones = lit(stones, *AT, lamp, 0.9)

    return stones


def footing_course(stones, random):
    """The course of brick the footing ends on, as the ledge beside it goes on with it: worn, its joints dark."""
    body = stones[COURSE]
    body[..., :3] = BRICK[1]
    grain = random.random(body.shape[:2])
    body[grain < 0.2, :3] = BRICK[0]
    body[grain > 0.95, :3] = BRICK[3]
    body[0, :, :3] = BRICK[2]
    body[1:, JOINTS, :3] = BRICK[0]
    stones[[COURSE.start - 1, COURSE.stop], :, :3] = MORTAR
    stones[COURSE, :][:, JOINTS, :3] = MORTAR


def broken_out(piece):
    """Its raw break: paler brick up its left side and its top, the cool of the shade down its right and under it."""
    solid = piece[..., 3] > 0
    near = np.pad(solid, 1)
    upper = solid & ~(near[:-2, 1:-1] & near[1:-1, :-2])
    lower = solid & ~upper & ~(near[2:, 1:-1] & near[1:-1, 2:])
    piece[upper, :3] = piece[upper, :3] * 0.6 + np.array(BRICK[3]) * 0.4
    piece[lower, :3] = MORTAR

    return piece


def lump(random):
    piece = wall_there()
    footing_course(piece, random)
    piece[COURSE.stop + 1:, :, :3] = piece[COURSE.stop + 1:, :, :3] * 0.72 + np.array(BRICK[0]) * 0.28
    piece[..., 3] = np.where(lump_shape(), 255, 0)
    foot = walk(LUMP[1], random, 3)
    for x, short in enumerate(foot):
        piece[LUMP[0] - short:, x, 3] = 0

    return broken_out(piece)


def main():
    random = np.random.default_rng(672)
    save(lump_seam(random), 'dress/dig-lump-seam')
    save(lump(random), 'dress/dig-lump')


if __name__ == '__main__':
    main()
