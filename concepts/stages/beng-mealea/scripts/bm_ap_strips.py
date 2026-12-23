"""Her strips, frame by frame, in the order of notes/ap-sheet.md: slow in, a quick strike, long in the
fall, and in every loop a wave that runs down her hair and comes back to where it began.

What more than one strip shows is one frame of the packed sheet, wherever it stands on the grid.
"""
from dataclasses import replace

from bm_ap_combed import combed
from bm_ap_home import BEAD, EMBER, drawn_small
from bm_ap_light import BLUSH, GLOW, SKIN, from_face, gleaming, lines, warm
from bm_ap_looks import BLOWN, CURTAINS, EBBING, FLUNG, GATHERED, LEVEL, RISEN, STRUCK, THROWN, WANING
from bm_ap_rig import Wave
from bm_ap_shots import (AFLOAT, DRAWN_OUT, PAIRED, Shot, diving, drifting, folding, frame, idle, plunging, rising, setting_off,
                         sinking)
from bm_ap_small import ASLEEP, BUD, FLOWER, HALF, QUARTER, THIRD, smaller
from bm_ap_thorns import held, snapped
from bm_ap_wound import WOUND

REST = [idle(i / 8) for i in range(8)]
SHUT = [idle(i / 8, 'closed') for i in range(8)]
GOING = folding(0.45, 0.25, light=from_face(27, 44))
FOLDED = folding(1, 0.6, light=from_face(-9, -9))
LINED = folding(1, 0.6, light=lines)
WAKING = rising(0.34, 0.15)
LIFTING = rising(0.62, 0.3)
LIFTED = rising(1, 0.45)
LEVELLED = Shot('turned', hair=('levelling', 'levelling', 0), wave=Wave(0.3, 0.06))
DROPPING = Shot('lifted', 'wide', hair=('lift', 'sink', 0.7), wave=Wave(0.7, 0.16), lag=0.2, look=AFLOAT)
SETTLING = sinking(0.62, 0.8)
FALLEN = Shot('turned', 'closed', hair=('falling', 'falling', 0), wave=Wave(0.4, 0.1), look=THROWN, at=(-2, -2))
RIGHTED = Shot('drift', 'closed', hair=('laid', 'laid', 0), wave=Wave(0.6, 0.1))


def gathered():
    """All of her hair drawn in round her, before the gold comes into it."""
    return frame(folding(1, 0.4, 'smile'))


def dazed(turn, tips, trails, sinks=0):
    """Her head lolls to one side or comes through the middle, a little lower there, her brows knitted and her lids
    pressed shut, and the ends of her hair come after it."""
    return Shot(face='tight', wave=Wave(turn, 0.2, under=0.6), look=PAIRED, tips=tips, drag=(trails, 0), at=(0, sinks))


def shuddering(turn, aside):
    """She strains to one side and the cane holds where it was, tighter as she does; the ends of her hair only shiver, as
    a whole wave would knot them where the cane binds them."""
    return Shot(face='tight', hair=('snared', 'snared', 0), wave=Wave(turn, 0.42, below=0.36, under=0.35), look=PAIRED,
                at=(aside, 0), over=(held((-aside, 0), tight=abs(aside)),))


LASH = [
    Shot(hair=('hang', 'spread', 0.24), wave=Wave(0.1, 0.1)),
    Shot('turned', hair=('hang', 'spread', 0.6), wave=Wave(0.3, 0.1), at=(-2, 0)),
    Shot('side', hair=('hang', 'spread', 1), wave=Wave(0.55, 0.08), at=(-4, 0)),
    Shot('side', hair=('spread', 'spread', 1), wave=Wave(0.8, 0.08), lean=26, long=1.07, at=(-6, 0)),
    Shot('sweep', hair=('drop', 'drop', 0), wave=Wave(0.1, 0.05), at=(-2, 0)),
    Shot('sweep', hair=('under', 'under', 0), wave=Wave(0, 0.04), look=GATHERED, at=(0, 2)),
    Shot('sweep', hair=('swing', 'swing', 0), wave=Wave(0, 0.04), look=GATHERED, at=(2, 2)),
    Shot('swept', hair=('rise', 'rise', 0), wave=Wave(0, 0.04), look=RISEN, at=(4, 2), over=(combed,)),
    Shot('swept', hair=('lash', 'lash', 1), wave=Wave(0.1, 0.06), long=1.1, look=STRUCK, at=(4, 2), over=(combed,)),
    Shot('swept', hair=('lash', 'hang', 0.2), wave=Wave(0.45, 0.14, waves=1.2), look=EBBING, at=(4, 2), over=(combed,)),
    Shot('swept', hair=('bend', 'bend', 0), wave=Wave(0.6, 0.08), look=LEVEL, at=(2, 0), over=(combed,)),
    Shot('turned', hair=('spent', 'spent', 0), wave=Wave(0.7, 0.1), look=WANING),
    REST[6],
]


# a blink on every second round of the wave, and then she looks at her prey; `attack` and `ko` are asked of every
# sheet, and she never plays them
STRIPS = {
    'idle': [*REST, *REST[:3], idle(3 / 8, 'half'), SHUT[4], idle(5 / 8, 'half'), *[idle(i / 8, 'glance') for i in (6, 7)]],
    'walk': [drifting(i / 8) for i in range(8)],
    'attack': [REST[0]],
    'hurt': [
        Shot('struck', hair=('struck', 'struck', 0), look=BLOWN, at=(-2, 0)),
        Shot('struck', hair=('thrown', 'thrown', 0), wave=Wave(0.2, 0.08), look=BLOWN, at=(-4, -2)),
        FALLEN,
        RIGHTED,
    ],
    'ko': [REST[0]] * 9,
    'apSwoop': [
        Shot('drift', hair=('hang', 'drift', 0.62), wave=Wave(0.1, 0.12), at=(-2, 0)),
        replace(LEVELLED, at=(-4, 0)),
        Shot('dive', hair=('drift', 'stream', 0.86), wave=Wave(0.5, 0.08), look=DRAWN_OUT, at=(-6, -2)),
        *[diving(i / 3) for i in range(3)],
        Shot('side', hair=('carried', 'carried', 0), wave=Wave(0.3, 0.06), at=(2, 0)),
        LEVELLED,
        Shot('turned', hair=('levelling', 'drift', 0.75), wave=Wave(0.4, 0.14)),
        # on the way from the second to the third, her hair lifting off the level
        Shot('turned', hair=('levelling', 'levelling', 0), wave=Wave(0.42, 0.06), tilt=20, at=(-6, 0)),
    ],
    'hairLash': LASH,
    'apWisps': [
        REST[1],
        WAKING,
        LIFTING,
        rising(0.72, 0.45, 'parted', at=(2, 0)),
        rising(0.66, 0.6, 'parted', at=(2, 0)),
        DROPPING,
        SETTLING,
        REST[7],
    ],
    'lightsOut': [
        SHUT[0],
        GOING,
        folding(0.8, 0.4, light=from_face(-9, 26)),
        FOLDED,
        LIFTED,
        DROPPING,
        SETTLING,
        REST[7],
        LINED,
    ],
    'stoneFall': [
        WAKING,
        LIFTING,
        LIFTED,
        rising(1, 0.78, long=1.02),
        rising(1, 0.12, long=1.03),
        DROPPING,
        SETTLING,
    ],
    # she kindles with her eyes shut still, as the move that follows puts her light out again
    'falseLights': [REST[0], SHUT[0], GOING, FOLDED, LINED, GOING, SHUT[2], SHUT[4]],
    'apCaught': [
        Shot('back', hair=('flung', 'flung', 0), look=FLUNG, at=(-2, 0), over=(held((-3, -2), -14),)),
        Shot('drift', 'tight', hair=('laid', 'snared', 0.3), wave=Wave(0.3, 0.1, below=0.4), over=(held((-1, 1), 5),)),
        *[shuddering(*strain) for strain in ((0, 0), (0.1, 2), (0.93, 0), (0.84, -2))],
        replace(SHUT[2], over=(snapped(((-6, -2), 25), ((-6, 5), -25)),)),
        replace(REST[3], over=(snapped(((-10, 34), 60), ((-2, 30), -70), kept=0.45),)),
    ],
    # out of the ring of false lights no thorn holds her: dazed, her head lolls from side to side
    'apFound': [FALLEN, RIGHTED, dazed(0.1, 8, -9), dazed(0.35, 0, 5, 2), dazed(0.6, -7, 9), dazed(0.85, 0, -5, 2), REST[7]],
    'yield': [
        SHUT[0],
        idle(0.25, 'smile', light=gleaming(BLUSH)),
        idle(0.5, 'smile', look=replace(PAIRED, warm=0.24), light=gleaming(GLOW, down=0)),
        folding(0.15, 0.75, 'smile', look=replace(PAIRED, warm=0.52), light=gleaming(SKIN, down=30)),
        folding(0.55, 1, 'smile', light=warm),
        folding(1, 0.4, 'smile', light=warm),
        smaller(gathered, 0.76, (HALF, (-8, -18)), (FLOWER, (-13, -14)), (0.5, 0.36, 0.24, -0.2, -0.2, 0.14, 0.34)),
        smaller(gathered, 0.58, (THIRD, (-6, -14)), (BUD, (-10, -10)), (0.98, 0.84, 0.66, 0.4, 0.5, 0.78), throat=(-1, 6, 6)),
        smaller(gathered, 0.42, (QUARTER, (-4, -10)), None, (1.6,) * 5, shade=0.3, throat=(0, 5, 0), crown=(-6, 1)),
        drawn_small(ASLEEP, on=(8, 11)),
        drawn_small(EMBER, on=(9, 10)),
        drawn_small(BEAD),
    ],
    'setOff': [setting_off(0.48, 0), setting_off(0.6, 0)],
    # from one side to the other: she has turned round already, so the first still looks a little the old way
    'turn': [
        Shot('front', hair=('front', 'front', 0), wave=Wave(0.2, 0.1), look=CURTAINS, mirrored=True),
        Shot('front', hair=('front', 'front', 0), wave=Wave(0.45, 0.1), look=CURTAINS),
    ],
    # the steepest of a swoop, before she levels off into the streaming frames of `apSwoop`
    'plunge': [plunging(i / 3) for i in range(3)],
    # the ends of a lash that a stone has stopped, drawn over it
    'wound': WOUND,
}
