"""A small kit to try the generator and the inks with, and to start a real one from: tumbled blocks
under a mat of moss. No zone wears it."""
import numpy as np

from bm_inks import MOSS, ODD_STONE, SHADE as SHADES, STONE
from bm_kit_atlas import CELL, SCREEN, WALK, stacked
from bm_kit_fringe import hung
from bm_kit_grass import grown, shadow_under
from bm_kit_matter import calmed, cells, paint, shaded
from bm_kit_parts import stone_parts
from bm_kit_roots import creepers, threads
from bm_kit_strewn import recoloured

ZONE = 'moat'
STONES, ODD, GREEN, SHADE = STONE[ZONE], ODD_STONE[ZONE], MOSS[ZONE], SHADES[ZONE]

FILL = dict(base=3.0, joint=0.7, joint_tone=0.2, round=2.1, own=0.45, rough=0.4, broad=0.5, edge=1.5, faint=0.55)
EDGE = dict(base=3.5, joint_tone=0.4, round=1.6, own=0.3, rough=0.3, edge=1.2, deep=(7, 14), wide=(9, 16), left=1.1, right=1.2,
            wobble=0.12, square=2.8, rows_l=(11, 5, 9, 7), rows_r=(7, 9, 12, 4),
            corner_rows=dict(l=(9, 7), r=(10, 6), bl=(7, 9), br=(6, 10)))
HANG = dict(FILL, base=3.4, stone=(9, 7), least=7, fall=2.0, shade=0.2, outline=0.4, blunt=1.7,
            teeth=[(31, (18, 27), (8, 13)), (27, (12, 18), (6, 10)), (17, (8, 12), (4, 7))])
MAT = dict(least=3, locks=(4, 5, 6, 8, 11), apart=(3, 7), light=5.7, fall=4.6)
BLADES = [dict(blades=(3, 6), tall=(2, 5), spread=1.6, tip=5.6, every=(6, 15), root=1)]


def top(width, seed, colours, shade, ends=''):
    return shadow_under(grown(width, dict(mat=MAT, tufts=BLADES), colours, seed, ends), shade, (150, 90, 40))


def tuck(green, shade, hand):
    """The end of the lower ground's moss, leaning in against the higher face."""
    cell = top(CELL, 91, green, shade)[WALK:]
    x = np.arange(CELL) if hand == 'l' else CELL - 1 - np.arange(CELL)
    cell[np.arange(CELL)[:, None] > 6 - x[None]] = 0

    return cell


def fringe(stones, green):
    teeth = calmed(hung((SCREEN, 30), HANG, 15))
    beards = threads(teeth, dict(apart=12, long=(4, 12), tone=3.6, fades=2.0), 5)
    vines = creepers((SCREEN, 30), dict(tone=5.0, at=((22, 22), (30, 13), (97, 27), (140, 16), (188, 24), (262, 14), (333, 26))), 9)

    return stacked(paint(beards, green), paint(teeth, stones), paint(vines, green))


def kit(zone=ZONE):
    stones, green, shade = STONE[zone], MOSS[zone], SHADES[zone]
    blocks = cells((SCREEN, 128), (15, 11), 3, jitter=0.3, sizes=0.34, warp=1.2)
    tones = calmed(shaded(blocks, FILL))
    wall = recoloured(paint(tones, stones), blocks, ODD_STONE[zone], tones, 0.2, 8)

    spec = dict(seed=21, light=tuple(stones[6]), glow=40)
    tops = {key: top(width, seed, green, shade, ends) for key, width, seed, ends in
            (('run', 64, 41, ''), ('left', CELL, 42, 'l'), ('right', CELL, 43, 'r'), ('one', CELL, 44, 'lr'))}
    tucks = dict(TL=tuck(green, shade, 'l'), TR=tuck(green, shade, 'r'))

    return dict(stone_parts(EDGE, stones, shade, spec, tops, tucks), fill=wall, fringe=fringe(stones, green))
