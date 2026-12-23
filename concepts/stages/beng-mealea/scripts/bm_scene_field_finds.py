"""Three more things of the raiders' to break, so the Rubble Field shows none of its stores twice: a water jar that
has rolled over, a crate prised open on its straw, a lidded basket tied shut. In the frames of the other two sheets
(bm_props_breaks_camp.py): each whole and broken, then the kind this road leaves out."""
import numpy as np

from bm_props_bits import beam, shards, straw, torn, wet
from bm_props_breaks import FRAME
from bm_props_breaks_camp import fruit, framed, in_a_row, woven
from bm_props_matter import blank, lay, painted, put
from bm_props_parts import crate, girt, knot, petals
from bm_props_shapes import crack, ringed
from bm_props_sun import in_the_light_of
from bm_props_wood import board


# half as thick as it is, from its foot on the left to its mouth on the right
LAIN = [6, 7, 8.2, 9.2, 10, 10.4, 10.6, 10.6, 10.4, 10, 9.4, 8.6, 7.6, 6.2, 5, 4.4, 4.4, 5.4, 6.4, 6.4]


def jar_lying():
    """On its side where it rolled, its mouth to the right with the rag it was stopped with; the light falls on its
    upper flank, and a crack runs round its belly."""
    half = np.asarray(LAIN)[None]
    y, x = np.mgrid[0:22, 0:len(LAIN)]
    down = (y + 0.5 - 11) / half
    light = np.interp(down, (-1, -0.75, -0.4, 0, 0.5, 1), (0.6, 0.9, 0.8, 0.58, 0.4, 0.24)) - x * 0.004
    light[:, 16] -= 0.14
    out = put(blank(27, 22), ringed(np.where(np.abs(down) <= 1, light, np.nan)), 'clay')

    # the glaze it was dipped in, run down toward the foot in tongues
    glaze = x > 8 + np.array([0, 1, 2, 1, 0, -2, -3, -2, 0, 1, 0, -1, -3, -4, -2, 0, 1, 1, 0, -1, 0, 0])[:, None]
    mine = np.pad(glaze & (out.light[:, :len(LAIN)] > 0.1), ((0, 0), (0, 7)))
    out.ink[mine] = 'iron'
    out.light[5, 9:12] = 0.98

    crack(out.light, (5, 3), 14, 4)
    rag = ringed(np.array([[0.7, 0.8, 0.7, 0.6, 0.5], [0.8, 0.6, 0.86, 0.6, 0.4], [0.7, 0.5, 0.7, 0.5, 0.4], [0.6, 0.6, 0.5, 0.4, 0.3]]))

    return put(out, np.pad(rag, ((0, 1), (0, 0)), constant_values=np.nan), 'rust_cloth', 20, 9)


def jar_lying_broken():
    out = blank(*FRAME)
    lay(out, wet(38, 6), 4, 28)
    whole = jar_lying()
    whole.light[:, 12:] = np.nan
    lay(out, torn(whole, 5, 6, 4), 8, FRAME[1] - whole.height)

    return shards(out, ((1, 24), (3, 38), (0, 31), (2, 2)), 28, ('iron', 'clay'))


def crate_open():
    """Its lid off and leant against it, the carved stone it was packed for deep in the straw."""
    out = blank(38, 26)
    beam(out, (34, 25), (30, 5), 4.6, 'new_timber', 9, base=0.44)
    lay(out, petals(20, 5, ink='odd_stone'), 5, 2)
    straw(out, (1, 11), 28, 12, tall=6)
    lay(out, crate(30, 16, 26), 0, 10)
    straw(out, (4, 12), 9, 15, tall=3)

    return out


def crate_open_broken():
    out = blank(*FRAME)
    straw(out, (4, 28), 38, 7, tall=6)
    lay(out, petals(20, 5, ink='odd_stone'), 14, 17)
    beam(out, (3, 28), (18, 17), 4.6, 'new_timber', 3)
    beam(out, (30, 18), (45, 28), 4.6, 'new_timber', 6)
    put(out, board(24, 5, 11, base=0.5), 'new_timber', 10, 25)

    return straw(out, (12, 25), 20, 9, tall=3)


def lid(width):
    """A domed cover of the same weave, a loop of rope to lift it by."""
    face = woven(width, 9, 6)
    x = (np.arange(width) + 0.5) / width * 2 - 1
    gone = np.arange(9)[:, None] < 8 - np.sqrt(1 - x ** 2)[None] * 8
    face.light[gone] = np.nan
    face.light[0:9] = ringed(face.light)
    out = lay(blank(width, 12), face, 0, 3)
    put(out, ringed(np.full((4, 6), 0.8)), 'rope', width // 2 - 3, 0)

    return out


def basket_shut():
    out = blank(30, 24)
    lay(out, woven(28, 14, 4), 1, 10)
    lay(out, lid(30), 0, 0)
    girt(out, 17, 3, 27, ink='rust_cloth', thick=2)

    return knot(out, 12, 15, ink='rust_cloth')


def basket_shut_broken():
    out = blank(*FRAME)
    lay(out, torn(woven(28, 14, 4), 5, 5, 5, 3), 6, 16)
    lay(out, lid(24), 25, 18)

    return fruit(out, ((1, 26), (18, 25), (39, 26), (12, 24)))


def finds():
    frames = []
    for whole, broken in ((jar_lying, jar_lying_broken), (crate_open, crate_open_broken), (basket_shut, basket_shut_broken)):
        thing = whole()
        frames += [framed((thing, -(thing.width // 2))), broken()]

    return painted(in_the_light_of(in_a_row([*frames, blank(*FRAME), blank(*FRAME)]), 'moat'), 'moat')


FINDS = {'bm-breakables-field': finds}
