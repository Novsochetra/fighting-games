"""The terrace's mouldings from its walk line down: which band stands on which of the world's rows, how
far back its edge is, and how it is cut."""
import numpy as np

from bc_kit_lotus import petals, round_tones, slab

SIZE = (384, 256)
TURN = 128
CUT = dict(body=6, own=0.3, holds=(0.36, 0.26, 0.28, 0.1))
PLAIN = dict(own=0.42, chips=0.8)
# each band from the row it starts on (of 128): what it is, how far back its edge stands, its make
BANDS = (
    (24, 'slab', 0, dict(tones=(8, 7, 6.6, 6.2, 4.6, 1), wides=(26, 58))),
    (30, 'down', 1, dict(tall=10)),
    (40, 'slab', 1, dict(tones=(7.6, 5.4, 1.2), wides=(30, 60))),
    (43, 'slab', 0, dict(tones=(*round_tones(7, 7.6, 3), 1.2), wides=(34, 70))),
    (51, 'slab', 2, dict(tones=(7, 5, 1.4), wides=(30, 60))),
    (54, 'slab', 4, dict(tones=(3.2, 4.2, *([5.5] * 11), 5, 4.4, 1.6), wides=(18, 46))),
    (70, 'slab', 2, dict(tones=(7.4, 5.2, 1.2), wides=(30, 60))),
    (73, 'up', 1, dict(tall=10)),
    (83, 'slab', 0, dict(tones=(1.4, *round_tones(7, 7.4, 3), 1), wides=(34, 70))),
    (92, 'slab', 1, dict(tones=(7, *([5.6] * 10), 4.6, 1.4), wides=(22, 50))),
    (105, 'slab', 0, dict(tones=(6.8, *([5.4] * 12), 4.6, 1.4), wides=(20, 52))),
    (120, 'slab', 1, dict(tones=(6.8, *([5.4] * 11), 4.4, 1.2), wides=(24, 50))),
    (134, 'slab', 2, dict(tones=(7.2, 5.2, 1.4), wides=(30, 60))),
    (137, 'slab', 4, dict(tones=(3.4, 4.6, *([5.6] * 10), 4.8, 1.6, 1.2), wides=(18, 44))),
)


def band(kind, make, seed):
    if kind == 'slab':
        return slab(SIZE[0], make['tones'], make['wides'], PLAIN, seed)

    return petals(SIZE[0], make['tall'], CUT, seed, up=kind == 'up')


def bands():
    """The tones of the wall, two turns of the bands deep and each turn cut anew, and the edge's profile."""
    out, back = np.zeros(SIZE[::-1]), np.zeros(TURN, int)
    for turn in range(2):
        for number, (top, kind, inset, make) in enumerate(BANDS):
            made = band(kind, make, 100 * turn + number)
            rows = (np.arange(len(made)) + top + turn * TURN) % SIZE[1]
            out[rows] = made
            back[rows % TURN] = inset

    return out, back
