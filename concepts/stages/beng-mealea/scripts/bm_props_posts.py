"""The posts of the old road left standing in the pit, none like the next: one with its bracket whole, one
leaning, one with only a stump of its bracket."""
import numpy as np

from bm_props_bits import beam, splintered
from bm_props_matter import blank, lay, put
from bm_props_parts import girt, knot
from bm_props_shapes import crack
from bm_props_spans_down import GREY, lichen
from bm_props_wood import log, upright


def shaft(tall, seed, cracks):
    """A round post, cracked along its grain where the sun got at it."""
    out = put(blank(10, tall), upright(log, 10, tall, seed, base=0.54, streak=0.26), GREY)
    for x, y, long in cracks:
        out.light[y:y + long, x], out.light[y + 1:y + long - 1, x + 1] = 0.12, 0.86
        crack(out.light, (x, y + long - 1), 5, seed)

    return out


def braced_post(tall):
    out = blank(28, tall)
    for start, end in (((4, 5), (11, 17)), ((23, 5), (16, 17))):
        beam(out, start, end, 5.4, GREY, 7, base=0.5)

    lay(out, shaft(tall - 3, 5, ((5, 24, 9),)), 9, 3)
    put(out, log(28, 7, 6, base=0.62), GREY, 0, 0)
    knot(out, 11, 2)

    return lichen(out, 5, 4)


def leaning_post(tall):
    """Pushed over by the blocks at its foot, its bracket with it."""
    upright_one = blank(28, tall)
    beam(upright_one, (4, 6), (11, 18), 5.4, GREY, 9, base=0.5)
    lay(upright_one, shaft(tall - 3, 8, ((4, 12, 7), (6, 30, 6))), 9, 3)
    put(upright_one, log(25, 7, 11, base=0.6), GREY, 0, 0)
    out = blank(33, tall)
    for y in range(tall):
        aside = round((tall - 1 - y) * 0.1)
        for values, given in ((out.light, upright_one.light), (out.ink, upright_one.ink)):
            values[y, aside:aside + 28] = given[y]

    girt(out, 21, 11, 23, thick=3)

    return lichen(out, 11, 5)


def bare_post(tall):
    """Its bracket gone but for one splintered end, its top rotted to a point."""
    out = blank(28, tall)
    lay(out, shaft(tall - 2, 12, ((3, 9, 10), (6, 22, 5))), 9, 2)
    x = np.arange(10)
    rot = np.interp(x, (0, 2, 4, 6, 9), (7, 3, 0, 2, 5)).round().astype(int)
    for column, gone in enumerate(rot):
        out.light[:2 + gone, 9 + column], out.ink[:2 + gone, 9 + column] = np.nan, ''
        out.light[2 + gone, 9 + column] = 0.94

    beam(out, (20, 11), (25, 6), 5, GREY, 9, base=0.56)
    splintered(out, (26, 5), (1, -0.6), 4, 4)
    knot(out, 16, 10)

    return lichen(out, 17, 4)
