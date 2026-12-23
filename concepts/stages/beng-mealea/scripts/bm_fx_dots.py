"""The smallest things in the air: fireflies that open and close, moths round a lamp, leaves that
turn as they fall, motes in a shaft."""
import numpy as np

from bm_fx_splash import tones_of
from bm_fx_tools import dots, lit, painted, round_cover
from bm_inks import HER_LIGHT, KRAMA, MARIGOLD, SUN
from bm_kit_matter import ramp

GLOW = ramp('#5b6b1c', '#a3ad3c', '#dfe487', '#fdffdc')
# in her light a moth is as pale as she is, one wing always nearer than the other
MOTH = ('4...3|44.3.|.423.|..2..', '..4..|.443.|..23.|..2..', '.....|.43..|.42..|..32.', '.....|.423.|44.23|4...3')
LEAF_TURN = ('....|1343|.23.', '..4.|.43.|13..', '.4..|.3..|.2..', '.3..|.44.|..21', '....|2431|....', '..1.|.33.|24..')


def grids(drawings, colours):
    return [painted(tones_of(drawing.replace('|', '\n')), colours) for drawing in drawings]


def firefly():
    """Dark, waking, bright, fading: hold the first for as long as the night is."""
    return [lit(round_cover(11, 11, 0.26, share), GLOW, peak) for share, peak in ((0.2, 0.16), (0.5, 0.6), (0.7, 1), (0.45, 0.45))]


def motes(width, height, count, colours, seed, frames=4):
    """A field of dust in a beam, each speck drifting and lit in turn."""
    random = np.random.default_rng(seed)
    specks = [(random.uniform(2, width - 3), random.uniform(2, height - 3), random.uniform(0, 1), random.integers(1, 3))
              for _ in range(count)]
    out = []
    for i in range(frames):
        turn = i / frames
        spots = []
        for x, y, beat, big in specks:
            bright = 0.5 + 0.5 * np.sin(2 * np.pi * (turn + beat))
            place = (x + 1.4 * np.sin(2 * np.pi * (turn + beat * 3)), y + 1.2 * np.cos(2 * np.pi * (turn + beat)))
            colour = colours[round(bright * (len(colours) - 1))]
            spots += [(place[0], place[1], colour)]
            spots += [(place[0] + 1, place[1], colour * 0.55)] if big == 2 and bright > 0.5 else []

        out.append(dots(width, height, spots))

    return out


def pictures():
    sun = {zone: np.array(SUN[zone], float) * np.array([[0.22], [0.5], [0.8], [1]]) for zone in ('field', 'pass')}

    return {
        'firefly': firefly(),
        'moth': grids(MOTH, HER_LIGHT),
        'leaf-gold': grids(LEAF_TURN, MARIGOLD[:5]),
        'leaf-red': grids(LEAF_TURN, KRAMA[1:6]),
        'motes-gold': motes(64, 96, 26, sun['field'], 6),
        'motes-pale': motes(64, 96, 26, sun['pass'], 8),
    }
