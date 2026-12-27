"""Small dust out of the painted puffs and wisps (`pk_dust_own.py`), in three flat tones. The painted puffs stand on a ruled foot, so none is
used whole: what lies on the ground is the drawn-out strokes of a wisp, and on it, or lifted off it, the head of a puff without its lowest
rows.

    from pk_dust_painted_parts import frame, saved
"""
import re
from collections import Counter
from functools import cache

import numpy as np

from pk_dust_own import things
from pk_moat_painted_keep import ASSETS, kept
from pk_own_grid import trimmed
from pk_wall_painted_cut import LUMA, flip, lay_on, solid

SPRITES = ASSETS / 'sprites' / 'fx'
# dark to light: over the sand, over the brown stones of the galleries, and over the mud of the lake. Till a strip is saved its pixels hold
# the numbers of their tones
SHADE, BODY, LIT = 0, 1, 2
SAND = ((171, 129, 80), (205, 167, 108), (230, 202, 149))
STONE = ((114, 82, 58), (147, 106, 71), (190, 143, 89))
MUD = ((189, 139, 82), (219, 172, 107), (241, 205, 144))
# how light each kind is where a tone begins, and the tones
TONES = {'puff': ((205,), (BODY, LIT)), 'dusk-puff': ((140,), (SHADE, BODY)), 'wisp': ((200,), (BODY, LIT)), 'dusk-wisp': ((135,), (SHADE, BODY)),
         'running': ((130, 205), (SHADE, BODY, LIT))}
# a part of a puff: its kind, and which
PARTS = {'crumb': ('puff', 7), 'dim-head': ('dusk-puff', 5), 'dim-tuft': ('dusk-puff', 6), 'dim-crumb': ('dusk-puff', 7)}
# a wisp made shorter: its kind, which, and whether it is a tone darker than it is painted
WISPS = {'haze': ('dusk-wisp', 1, 0), 'thread': ('dusk-wisp', 0, 0), 'glow': ('wisp', 0, 0), 'gleam': ('wisp', 0, 1)}
# the fewest columns of either end that a wisp keeps, and what one costs that its cut lies off the middle
END, OFF = 5, 0.15


def toned(kind, number):
    piece = things(kind)[number]
    starts, tones = TONES[kind]
    tone = calm(np.array(tones, float)[np.searchsorted(starts, piece[..., :3] @ LUMA)], solid(piece))

    return np.dstack([tone, tone, tone, piece[..., 3]])


def calm(tone, there):
    """A pixel that is alone in its tone takes the one that most beside it have."""
    out = tone.copy()
    for y, x in np.argwhere(there):
        beside = [tone[row, column] for row, column in ((y, x - 1), (y, x + 1), (y - 1, x), (y + 1, x))
                  if 0 <= row < there.shape[0] and 0 <= column < there.shape[1] and there[row, column]]
        if beside and tone[y, x] not in beside:
            out[y, x] = Counter(beside).most_common(1)[0][0]

    return out


@cache
def shorter(name, wide):
    """A wisp with a stretch of its middle left out, where the two ends are most alike."""
    kind, number, darker = WISPS[name]
    piece = toned(kind, number)
    there, gone = solid(piece), piece.shape[1] - wide

    def cost(at):
        ends, tones = there[:, at - 1] != there[:, at + gone], piece[:, at - 1, 0] != piece[:, at + gone, 0]

        return 3 * ends.sum() + (ends | tones & there[:, at - 1]).sum() + OFF * abs(at - wide / 2)

    at = min(range(END, wide - END + 1), key=cost)
    piece = trimmed(np.delete(piece, slice(at, at + gone), 1))
    piece[..., :3] = np.maximum(piece[..., :3] - darker, SHADE)

    return piece


@cache
def part(name):
    """`crumb`; `crumb-2`, without its lowest two rows; `haze18`, that wisp in so many columns."""
    name, wide, low = re.fullmatch(r'([a-z]+(?:-[a-z]+)?)(\d*)(?:-(\d))?', name).groups()
    if wide:
        return shorter(name, int(wide))
    piece = toned(*PARTS[name])

    return trimmed(piece[:len(piece) - int(low or 0)])


def laid(on, text, middle, turned):
    """`text`: parts from the farthest to the nearest, each with how far out its middle is and how many rows it is off the ground."""
    for word in filter(None, map(str.strip, text.split(','))):
        name, out, up = word.split()
        piece = flip(part(name)) if turned else part(name)
        high, wide = piece.shape[:2]
        lay_on(on, piece, middle + int(np.round((-int(out) if turned else int(out)) - wide / 2)), len(on) - int(up) - high)


def frame(size, text, middle=None):
    """What runs to the right, after a bar what runs to the left, and after another what stays in the middle."""
    on = np.zeros((size[1], size[0], 4))
    for turned, side in enumerate(text.split('|')):
        laid(on, side, size[0] // 2 if middle is None else middle, turned == 1)

    return on


def inked(on, ramp):
    return np.where(solid(on)[..., None], np.dstack([np.array(ramp, float)[on[..., 0].astype(int)], on[..., 3]]), 0)


def saved(name, frames, ramp):
    kept(name, inked(np.concatenate(frames, 1), ramp), folder=SPRITES)
