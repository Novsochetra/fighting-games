"""Loose blocks for every heap that is built up of them, and the crates of the passages under their tarp."""
from bm_props_bits import cord
from bm_props_covers import SCARF, SCARF_INKS
from bm_props_matter import blank, drawn, lay, outlined, put
from bm_props_parts import crate, draped, knot, shaded
from bm_props_shapes import stone


def rubble(out, blocks, seed, ink='stone', odd=(2, 5)):
    """Loose blocks: (left, top, wide, tall), the far ones first."""
    for i, (left, top, wide, tall) in enumerate(blocks):
        face = stone(wide, tall, seed + i, base=0.5 + 0.04 * (i % 3), wear=1)
        put(out, face, 'odd_stone' if i in odd else ink, left, top)

    return out


def stowed(out):
    """A rope over the cloth from corner to corner of the pile, tied off on the lower crate."""
    cord(out, (12, 1), (21, 21))
    cord(out, (13, 1), (22, 21), light=0.4)

    return knot(out, 19, 20)


def tarped_crates():
    """The camp's stores: two crates high, tarred cloth over one shoulder."""
    out = blank(48, 42)
    lay(out, crate(46, 24, 4), 1, 18)
    lay(out, crate(32, 19, 9), 9, 0)
    shaded(out, (10, 19, 44, 22), 0.2)
    tops = [9, 6, 4, 2, 1] + [0] * 17 + [1, 1]
    foots = [30, 31, 31, 30, 29, 29, 29, 28, 26, 25, 24, 23, 21, 19, 18, 17, 15, 13, 12, 11, 9, 8, 7, 6]
    draped(out, tops, foots, 17, 'tarp', 3, 0, base=0.56, fold=0.3)
    stowed(out)
    lay(out, drawn(SCARF, SCARF_INKS), 31, 0)

    return outlined(out, but=('rope',))
