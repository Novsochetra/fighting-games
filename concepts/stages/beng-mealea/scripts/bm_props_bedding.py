"""What the raiders sleep on and drink from: their mats rolled long and tied, seen from the side only, and
a gourd on its strap."""
import numpy as np

from bm_props_bits import cord
from bm_props_matter import blank, lay, put
from bm_props_parts import girt, shaded
from bm_props_shapes import ringed, turned
from bm_props_wood import twist

GOURD = [1.4, 1.6, 1.4, 1.2, 1.6, 2.6, 3.6, 4.2, 4.2, 3.6, 2.8, 2.8, 4, 5.4, 6.4, 7, 7.2, 7, 6.4, 5.2, 4]


def rolled_mat(long, thick, seed, ties, ink='straw'):
    """One mat rolled up, along its length: woven straw, a red thread near each end, two ties that bite in."""
    y, x = np.mgrid[0:thick, 0:long]
    down = (y + 0.5) / thick * 2 - 1
    inset = np.maximum(0, np.abs(down) * 3.4 - 1.6)
    inside = (x >= inset) & (x <= long - 1 - inset)
    light = np.interp(down, (-1, -0.6, -0.15, 0.45, 1), (0.66, 0.86, 0.68, 0.48, 0.28))
    light = light + np.where((x + y * 2) % 4 < 2, 0.045, -0.045) - (x / long - 0.5) * 0.06
    # the end of the mat, lying along the roll
    light = np.where((y == round(thick * 0.62)) & (x > 3) & (x < long - 4), light - 0.26, light)

    out = put(blank(long, thick), ringed(np.where(inside, light, np.nan)), ink)
    for left in (4, long - 7):
        band = out.light[1:-1, left:left + 2] > 0.1
        out.ink[1:-1, left:left + 2][band] = 'krama'
        out.light[1:-1, left:left + 2][band] -= 0.26

    for left in ties:
        put(shaded(out, (left + 2, 1, left + 3, thick - 1), 0.24), twist(thick, 2).T, 'rope', left, 0)
        out.light[[0, -1], left:left + 2] = np.nan
        out.ink[[0, -1], left:left + 2] = ''
        out.light[[1, -2], left:left + 2] = 0.0

    return out


def mats():
    """Three rolls where somebody slept: two on the floor, a short one across them."""
    out = blank(38, 21)
    lay(out, rolled_mat(38, 11, 40, (10, 26)), 0, 10)
    lay(out, rolled_mat(31, 11, 41, (8, 21)), 3, 1)

    return shaded(out, (4, 12, 34, 14), 0.2)


def gourd():
    """A gourd of water, its strap slung round its waist and over its neck."""
    out = blank(17, 24)
    put(out, turned(GOURD, 4, base=0.6, gloss=0.26, tilt=0.12), 'rope', 0, 3)
    put(out, np.array([[0.2, 0.6, 0.8, 0.2], [0.2, 0.7, 0.5, 0.2], [0.1, 0.5, 0.4, 0.1]]), 'new_timber', 6, 0)
    for start, end in (((9, 4), (12, 6)), ((12, 6), (14, 10)), ((14, 10), (13, 14)), ((13, 14), (10, 14))):
        cord(out, start, end, 'krama', 0.62)
        cord(out, (start[0] + 1, start[1]), (end[0] + 1, end[1]), 'krama', 0.2)

    return girt(out, 13, 5, 11, 'krama')
