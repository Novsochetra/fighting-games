"""What the flood gives away and carries: the hidden diver's reed and bubbles, and small things that
drift.

    reed-0..3       15 x 24: a cut reed that breathes, a ring round it; row 17 is the line
    bubbles-0..3    15 x 14: bubbles that come up and burst; row 9 is the line
    drift-*         straw, leaves, a twig, a lotus pod: single pictures that lie on the line
"""
import numpy as np

from pd_fx_touch import HALF, dot, ring
from pd_fx_tools import FOAM, FRAMES, PEWTER, array, drawn, picture

STRAW = [(226, 194, 112), (190, 150, 74), (120, 88, 46)]
LEAF = [(150, 150, 84), (104, 112, 58), (62, 70, 42)]
DEAD = [(178, 110, 58), (134, 76, 42), (80, 48, 32)]
CANE = [(206, 188, 112), (160, 138, 74), (98, 84, 48)]
BARK = [(142, 116, 84), (98, 76, 54), (58, 44, 34)]


def reed(frame):
    """Three pixels of cane, cut at a slant, so it is seen by who looks for it."""
    out = np.zeros((24, 15, 4))
    halo = ring(15, 5, 3 + frame, 255 if frame < 3 else HALF, -9 if frame < 2 else -0.4, 61)
    out[15:20][halo[..., 3] > 0] = halo[halo[..., 3] > 0]
    nod = 1 if frame == 2 else 0
    for y in range(1 + nod, 18):
        tilt = 1 if y < 7 else 0
        for i, tone in enumerate(CANE):
            if y - nod - 1 >= i:
                dot(out, 6 + i + tilt, y, tone if y not in (6 + nod, 12) else CANE[2])

    for x in range(5, 10):
        dot(out, x, 18, PEWTER[2], HALF)

    if frame == 1:
        dot(out, 7, 0, FOAM, HALF)

    return out


# domes that stand on the line, swell and burst, one after another
BUBBLES = [
    ['...............', '...w.....w.....', '.........p.....', '....ww.........', '...w.pq...ww...', '...wppq..wqpq..', '.qwwwwwwqwwwww.'],
    ['...............', '....w..........', '..w...w........', '...........w...', '....w.....w.p..', '..w...w...wppq.', '.wwqwwwwwwwwwwq'],
    ['..........w....', '........w...w..', '..........w....', '..ww...........', '.w.pq...w...w..', '.wppq.ww.......', 'wwwwwwwqwwwwwq.'],
    ['..w............', 'w...w..........', '.........ww....', '........w.pq...', '..w....w.ppq...', '......ww.ppq.w.', '.wwqwwwwwwwwwwq'],
]


def bubbles(frame):
    out = np.zeros((14, 15, 4))
    out[3:10] = array(drawn(BUBBLES[frame], {'w': FOAM, 'p': PEWTER[3], 'q': PEWTER[1]}))

    return out


KEY = {'s': STRAW[0], 't': STRAW[1], 'u': STRAW[2], 'l': LEAF[0], 'm': LEAF[1], 'n': LEAF[2], 'd': DEAD[0], 'e': DEAD[1],
       'f': DEAD[2], 'b': BARK[0], 'c': BARK[1], 'k': BARK[2], 'w': FOAM, 'p': PEWTER[3], 'q': (*PEWTER[2], HALF)}
DRIFT = {
    'straw': ['....s.......s....', '.ss..s.s..ss.....', 's.tsstsssts.sss..', '.uttutttuttutttuu', '..qppppppppppq...'],
    'leaves': ['...l......d..', '.llml..dde...', 'lmmmnm.deeef.', '.nnn.lmmnff..', '..pppppppq...'],
    'twig': ['...........b...', '.b....l...b....', '..bb.lml.bc....', 'bbcbbbbbbcbbbbb', '.kkckkkkkkkkck.', '...qppppppq....'],
    'pod': ['..mmmm..', '.lmnmnm.', 'lmnmmnmn', '.cbbbck.', '..ckkk..', '.qpppq..'],
}


def build():
    out = {f'drift-{name}': drawn(rows, KEY) for name, rows in DRIFT.items()}
    for frame in range(FRAMES):
        out[f'reed-{frame}'] = picture(reed(frame))
        out[f'bubbles-{frame}'] = picture(bubbles(frame))

    return out
