"""The raiders' camp: a pot on the fire, washing on a line, stones picked out to go."""
import numpy as np

from bm_props_bits import beam, cord, heap
from bm_props_hides import rubble
from bm_props_lamps import FLAMES, flame, warmed
from bm_props_matter import blank, lay, outlined, put
from bm_props_parts import knot, petals, roped
from bm_props_shapes import stone, turned
from bm_props_wood import bamboo, cloth, upright
from bm_props_worn import chipped, shouldered, stained, sunlit


def pot_cold():
    """The camp's rice pot on three stakes over dead ash."""
    out = blank(34, 34)
    lay(out, heap(22, 6, 5, 'iron', base=0.56), 6, 28)
    rubble(out, [(1, 27, 8, 7), (25, 27, 8, 7)], 21, odd=(1,))
    for start, end in (((3, 32), (18, 1)), ((31, 32), (15, 1))):
        beam(out, start, end, 3.6, 'bamboo', 5, base=0.54)

    cord(out, (16, 4), (16, 12))
    cord(out, (17, 4), (17, 12), light=0.5)
    pot = turned([5, 7, 7, 6, 7.4, 8.6, 9, 9, 8.6, 7.6, 6, 4], 3, base=0.36, gloss=0.3)
    put(out, pot, 'iron', 8, 11)

    return knot(out, 14, 1)


def pot_hot():
    """The same pot on the boil: a frame for each beat of the fire."""
    frames = []
    for i in range(4):
        out = pot_cold()
        for j, x in enumerate((11, 16, 21)):
            lay(out, flame(FLAMES[(i + j) % 4]), x - 2, 25 - (j == 1))

        beam(out, (8, 32), (26, 31), 3.4, 'new_timber', 4, base=0.36)
        out.ink[31:33, 9:25] = np.where(out.light[31:33, 9:25] > 0.3, 'flame', out.ink[31:33, 9:25])
        frames.append(warmed(out, (16, 30), 11))

    return frames


def krama_line(beat):
    """A red krama and a shirt drying on a line between two canes, lifted by the wind."""
    out = blank(56, 40)
    for x in (1, 50):
        put(out, upright(bamboo, 5, 40, 3 + x, base=0.6), 'bamboo', x, 0)

    for x in range(5, 51):
        y = 4 + round(3 * np.sin((x - 5) / 45 * np.pi))
        out.light[y, x], out.ink[y, x] = 0.7 - 0.3 * (x % 3 == 0), 'rope'

    hang_cloth(out, 9, 18, 21, beat, 'krama')
    hang_cloth(out, 31, 14, 15, beat + 1.4, 'indigo', checks=False)

    return out


def hang_cloth(out, left, wide, long, beat, ink, checks=True):
    """A cloth over the line, its foot swinging, checked in pale thread as a krama is."""
    x = np.arange(wide)
    swing = np.sin(beat * np.pi / 2 + x * 0.5)
    tops = [4 + round(3 * np.sin((left + i - 5) / 45 * np.pi)) for i in range(wide)]
    foots = [tops[i] + long + round(1.6 * swing[i]) for i in range(wide)]
    face = cloth(tops, foots, 9, base=0.56, fold=0.2, every=4.5, lean=0.18 * np.sin(beat * np.pi / 2))
    piece = put(blank(wide, face.shape[0]), face, ink)
    if checks:
        y, across = np.mgrid[0:piece.height, 0:wide]
        pale = ((across % 5 == 2) ^ ((y - tops[0]) % 5 == 2)) & (piece.light > 0.1)
        piece.ink[pale] = 'tarp'
        piece.light[pale] = np.clip(piece.light[pale] + 0.16, 0, 1)

    return lay(out, outlined(piece), left, 0)


def carvings():
    """Petal blocks and a drum tied two high, picked out for the carts."""
    out = blank(38, 30)
    lay(out, petals(24, 3), 7, 1)
    put(out, stone(20, 18, 12, base=0.54), 'stone', 0, 12)
    put(out, stone(19, 18, 13, base=0.5), 'odd_stone', 19, 12)
    chipped(out, (0, 12, 3), (37, 12, 4), (30, 1, 3), seed=4)
    sunlit(stained(out, 5, 14, 11, 4), 6)
    for x in (11, 26):
        roped(out, x, 1, 29)
        knot(out, x - 1, 10)

    return shouldered(out, 14, 9, 6, deep=2, tufts=False)
