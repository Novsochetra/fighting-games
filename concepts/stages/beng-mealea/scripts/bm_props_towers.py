"""The raiders' bamboo towers, no two tied up alike: the lookouts by the water with crossed braces, the watch
on the roofs with one long one. Whatever cane was at hand, so an end runs over and a leg is two canes long."""
import numpy as np

from bm_props_bits import beam, cord
from bm_props_decks import plank_ends
from bm_props_matter import blank, drawn, lay, put
from bm_props_parts import girt, knot, shaded
from bm_props_wood import bamboo, upright

TALL = 48
LEFT, RAIL = 3, 34
# a strip of a red krama knotted round the rail, its two tails of two lengths
RAG = ('.kkkkk..', 'krrwrrk.', '.kkrrkk.', '..krrrk.', '..krkrrk', '.krrkkwk', '.kwrk.kk', '.krrk...', 'krrk....', 'krwk....', 'krrk....', '.kwk....',
       '..k.....')
RAG_INKS = dict(k=('krama', 0.0), r=('krama', 0.58), w=('tarp', 0.86))


def legs(out, width, spliced):
    """Two legs and the lower rail between them; the `spliced` one is two canes lashed where they lap."""
    for i, x in enumerate((LEFT, width - 9)):
        put(out, upright(bamboo, 6, TALL - 6, 11 + i + width, base=0.58 - 0.05 * i), 'bamboo', x, 7)
        if i == spliced:
            put(out, upright(bamboo, 5, 25, 5 + width, base=0.64 - 0.05 * i), 'bamboo', x + (4 if i == 0 else -3), TALL - 24)
            for y in (27, 37):
                girt(out, y, x - 3 * i, x + 9 - 3 * i, thick=2)

    return out


def floor_on(out, width, seed, low):
    put(out, bamboo(width - 2, 5, 21 + width, base=0.5), 'bamboo', 1, 5)
    shaded(out, (2, 10, width - 2, 13), 0.24)
    plank_ends(out, width, seed, 'bamboo', (4, 6), 6, low)
    for x in (LEFT, width - 10):
        knot(out, x + 1, 5)

    return out


def lower_rail(out, start, end, seed):
    put(out, bamboo(end - start, 4, seed, base=0.5), 'bamboo', start, RAIL)
    knot(out, start + 1, RAIL - 1)

    return knot(out, end - 7, RAIL - 1)


def crossed(out, width, over):
    """Braces tied where they cross; the front one was cut too long and runs on past its lashing by `over`."""
    beam(out, (width - 10, TALL - 8), (9, 17), 4, 'bamboo', 5, base=0.34)
    far = np.array([width - 10, 16]) + np.array([width - 19, -(TALL - 25)]) / (width - 19) * over
    beam(out, (8, TALL - 9), far, 4, 'bamboo', 6, base=0.44)

    return far


def rope_tail(out, x, top, long):
    """The end of a lashing nobody cut off."""
    cord(out, (x, top), (x + 1, top + long // 2))

    return cord(out, (x + 1, top + long // 2), (x, top + long), light=0.6)


def lookout(width):
    out = blank(width, TALL + 1)
    far = crossed(out, width, 8)
    legs(out, width, spliced=1 if width > 50 else 0)
    beam(out, (width - 14, 18.5), far, 4, 'bamboo', 6, base=0.5)
    floor_on(out, width, 31, low=3 if width > 50 else 6)
    lower_rail(out, 1, width - 3, 23)
    knot(out, width // 2 - 3, TALL // 2 + 3)
    if width > 50:
        rope_tail(out, width // 2 + 1, TALL // 2 + 9, 8)
        return lay(out, drawn(RAG, RAG_INKS), 14, 5)

    return rope_tail(out, width - 14, 10, 14)


def watch(width):
    """One brace corner to corner, a short one under the floor at its other end."""
    out = blank(width, TALL + 1)
    wide = width > 50
    start, end = ((width - 8, TALL - 7), (10, 14)) if wide else ((7, TALL - 7), (width - 10, 14))
    beam(out, start, end, 4.6, 'bamboo', 7, base=0.42)
    legs(out, width, spliced=0 if wide else 1)
    beam(out, *((((width - 8, 27), (width - 21, 10))) if wide else ((7, 27), (20, 10))), 4, 'bamboo', 8, base=0.46)
    floor_on(out, width, 37, low=8 if wide else 2)
    lower_rail(out, *((1, width - 1) if wide else (2, width - 3)), 29)
    knot(out, width - 12 if wide else 6, TALL - 13)
    if wide:
        return rope_tail(out, 23, 10, 17)

    return lay(out, drawn(RAG, RAG_INKS), width - 20, 5)
