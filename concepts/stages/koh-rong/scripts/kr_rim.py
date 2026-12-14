"""The moon's rim on the Cove's pieces, on their right sides only (round-4 review row 22). The
keyed cut left a pale 1 px ring round masts, ropes and foliage, and the old rim lit every edge open
to the upper right, tops too, so the rig and the cliff's crown read as cut out. Here the ring goes
first (each edge pixel paler than the pixel inside it takes that pixel's colour, a shade darker),
then only the edges open to the right catch the moon.
"""
import numpy as np
from scipy import ndimage

from kr_cut import array, picture

MOON = (214, 232, 244)


def defringed(values):
    solid = values[..., 3] > 0
    edge = solid & ~ndimage.binary_erosion(solid)
    lum = values[..., :3].mean(axis=2)
    height, width = solid.shape
    for y, x in zip(*np.nonzero(edge)):
        inner = [(y + dy, x + dx) for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0))
                 if 0 <= y + dy < height and 0 <= x + dx < width and solid[y + dy, x + dx] and not edge[y + dy, x + dx]]
        if not inner:
            darker = values[y, x, :3] * 0.6 if lum[y, x] > 110 else values[y, x, :3]
            values[y, x, :3] = darker
            continue

        iy, ix = inner[0]
        if lum[y, x] > lum[iy, ix] + 12:
            values[y, x, :3] = values[iy, ix, :3] * 0.85

    return values


def right_rim(piece, share=0.6, moon=MOON):
    # the ring taken off, then a rim on the right-open edge of anything two pixels wide or more;
    # a one pixel rope takes only a faint touch
    values = defringed(array(piece))
    solid = values[..., 3] > 0
    left_open = solid & ~np.pad(solid, ((0, 0), (1, 0)))[:, :-1]
    right_open = solid & ~np.pad(solid, ((0, 0), (0, 1)))[:, 1:]
    thick = right_open & ~left_open
    values[thick, :3] += (np.array(moon) - values[thick, :3]) * share
    # a pale one pixel rope reads as an outline: ropes go dark, with only a faint touch of moon
    thin = right_open & left_open
    pale = values[..., :3].mean(axis=2) > 95
    values[thin & pale, :3] *= 0.55
    values[thin, :3] += (np.array(moon) - values[thin, :3]) * 0.12
    values[left_open & ~right_open, :3] *= 0.8
    # a pale left edge (rope or spar) goes well down: only the right side catches the moon
    values[left_open & ~right_open & (values[..., :3].mean(axis=2) > 80), :3] *= 0.6
    # and a pale column one in from the left edge (the painting's own highlight) taken down too,
    # so the moon is on the right side only (round 5, row 17)
    second = solid & np.pad(left_open, ((0, 0), (1, 0)))[:, :-1] & ~right_open
    values[second & (values[..., :3].mean(axis=2) > 100), :3] *= 0.7

    return picture(values)
