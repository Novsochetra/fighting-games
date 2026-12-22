"""The Drowned Fields: dikes of hand-laid clay clods, straw and roots in them, under a mat of olive
grass and young rice."""
import numpy as np

from pd_kit_atlas import CELL, SCREEN, WALK, lay
from pd_kit_fields_hang import clay_fringe
from pd_kit_fields_turf import turf
from pd_kit_grass import grown, shadow_under
from pd_kit_matter import calmed, cells, paint, ramp, shaded
from pd_kit_parts import stone_parts
from pd_kit_strewn import flecks

CLAY = ramp('#2e261f', '#453a30', '#5c4f41', '#736452', '#8b7a62', '#a49173', '#bfab86')
GRASS = ramp('#262d16', '#3a4720', '#53622b', '#707e37', '#929a48', '#b5b75f', '#d9d389')
STRAW = ramp('#7a6338', '#a5874a', '#cdb068')
STUBBLE = ramp('#4c5226', '#8a7f43', '#bfa55e', '#e2cd8c')
ROOT = ramp('#3a2e24', '#55432f', '#6f5a3e', '#8a7450')
SHADE = (36, 30, 26)

FILL = dict(base=3.0, joint=0.5, joint_tone=1.5, round=0.7, own=0.2, rough=0.55, broad=0.6, edge=0.5, faint=0.05, patch=(26, 13))
EDGE = dict(base=3.0, joint_tone=1.8, round=0.8, own=0.3, rough=0.22, edge=0.4, deep=(5, 13), wide=(7, 13), left=0.35, right=0.9, wobble=0.16,
            square=2.6, sunk=0.5, rows_l=(6, 10, 9, 7), rows_r=(10, 6, 7, 9), corner_rows=dict(l=(10, 6), r=(9, 7), bl=(7, 9), br=(9, 7)))
HANG = dict(FILL, faint=0.6, broad=0.3, base=3.3, joint_tone=1.0, round=0.95, stone=(8, 6), warp=1.6, outline=0.8, fall=1.7, shade=0.7, lit=0.9)
SPEC = dict(seed=11, light=(236, 222, 170), glow=26)
MAT = dict(least=4, locks=(5, 6, 6, 7, 8, 10), apart=(2.5, 5.5), light=4.9, fall=3.6)
BLADES = [
    dict(blades=(3, 6), tall=(2, 5), spread=1.6, tip=4.6, every=(4, 9), root=1),
    dict(blades=(4, 7), tall=(4, 8), spread=1.8, tip=5.6, every=(11, 24), root=1),
]


def top(width, seed, ends=''):
    art = grown(width, dict(mat=MAT, tufts=BLADES), GRASS, seed, ends)

    return shadow_under(art, SHADE, (130, 70, 30))


def tuck(hand):
    """The end of the lower ground's grass, leaning in against the higher face."""
    cell = top(CELL, 91)[WALK:]
    x = np.arange(CELL) if hand == 'l' else CELL - 1 - np.arange(CELL)
    cell[np.arange(CELL)[:, None] > 6 - x[None]] = 0

    return cell


def fringe():
    return clay_fringe(dict(clay=CLAY, grass=GRASS, root=ROOT), HANG, 15)


def fill():
    clods = cells((SCREEN, 128), (11, 7), 8, sizes=0.45, warp=2.6)
    wall = paint(calmed(shaded(clods, FILL)), CLAY)
    straw = flecks((SCREEN, 128), dict(count=105, long=(2, 5), slope=0.5, tones=(0, 1, 1, 2)), 4)
    roots = flecks((SCREEN, 128), dict(count=39, long=(4, 10), slope=1.6, tones=(0, 1, 1)), 9)

    return lay(lay(wall, paint(roots, ROOT)), paint(straw, STRAW))


def kit():
    tops = dict(run=top(64, 41), left=top(CELL, 42, 'l'), right=top(CELL, 43, 'r'), one=top(CELL, 44, 'lr'))
    parts = stone_parts(EDGE, CLAY, SHADE, SPEC, tops, dict(TL=tuck('l'), TR=tuck('r')))

    return dict(parts, fill=fill(), fringe=fringe(), turf=turf(dict(clay=CLAY, grass=GRASS, stubble=STUBBLE), SHADE))
