"""The worn upper edge of a paving, a coping or a crust: one row of stone over the walk line, open at its joints, chipped
here and there and gone at a run's ends, so a top is no ruled line and its corners are round. The walk line itself has to
be whole to its last pixel, so whatever makes a top uneven stands over it.
"""
import numpy as np

from pk_sheet import light, solid
from pk_sheet_runs import LIP
from pk_sheet_stones import INK

EDGE = LIP - 1


def notched(run, below=2, dark=92):
    """The columns where a joint or a crack comes up to the walk line."""
    tone = light(run[LIP:LIP + below])

    return (tone < dark).any(0)


def chipped(width, random, apart, wide):
    """The columns where the edge is worn away: chips of `wide` pixels, `apart` from one another."""
    out, x = np.zeros(width, bool), int(random.integers(*apart))
    while x < width - wide[1]:
        length = int(random.integers(*wide))
        out[x:x + length] = True
        x += length + int(random.integers(*apart))

    return out


def edged(run, seed, apart=(9, 34), wide=(2, 8), lift=1.05):
    """A run of two cells with the row over its walk line laid as its upper edge."""
    random = np.random.default_rng(seed)
    bare = ~solid(run)[EDGE] & solid(run)[LIP]
    stays = bare & ~notched(run) & ~chipped(run.shape[1], random, apart, wide)
    # an edge one pixel long is a speck, not a stone
    stays &= np.roll(stays, 1) | np.roll(stays, -1)
    out = run.copy()
    out[EDGE, stays] = out[LIP, stays] * [lift, lift, lift, 1]

    return np.clip(out, 0, 255)


def edged_end(end, hand):
    """The same edge on the two cells of an end, worn off its outer corner; the walked pixel there is the line round it."""
    out = (end if hand == 'l' else end[:, ::-1]).copy()
    bare = ~solid(out)[EDGE] & solid(out)[LIP]
    bare[:1] = False
    out[EDGE, bare] = np.clip(out[LIP, bare] * [1.05, 1.05, 1.05, 1], 0, 255)
    out[LIP, 0] = [*INK, 255]

    return out if hand == 'l' else out[:, ::-1]


def edged_ends(parts):
    """A kit's `ends` and `risers` with that edge on them."""
    return {
        'ends': {hand: edged_end(parts['ends'][hand], hand) for hand in 'lr'},
        'risers': {hand: [edged_end(end, hand) for end in parts['risers'][hand]] for hand in 'lr'},
    }
