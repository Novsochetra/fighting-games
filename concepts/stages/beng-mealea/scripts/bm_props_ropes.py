"""Rope put away: a bundle of long loops hung from a peg by its bound neck, and a coil on the ground, turn
lying on turn."""
import numpy as np

from bm_props_lines import along
from bm_props_matter import blank, drawn, lay, put
from bm_props_shapes import ringed
from bm_props_wood import log, upright

# loops one inside the other, bound three times round the neck, seen from the front: cut by hand, as a rope
# two pixels thick has no room for a wrong one
BUNDLE = (
    '.....kkkkk......', '....kllmmdk.....', '....kkkkkkk.....', '....kllmmdk.....', '....kkkkkkk.....', '....kllmmdk.....',
    '....kkkkkkk.....', '...klmklmkdk....', '...klmklmkmdk...', '..klmklmkmkmk...', '..klmklmkmkmdk..', '.klmklmkkmdkmdk.',
    '.klmklmk.kmkmdk.', 'klmklmk..kmdkmdk', 'klmklmk...kmkmdk', 'klmklmk...kmkmdk', 'klmkllmk.kmmkmdk', 'kllmkllmkmmkmmdk',
    '.kllmkllmmkmmdk.', '.kklllmkkkmmmdk.', '..kkllllmmmmdk..', '....kkklmddkk...', '.......kkkk.....',
)
BUNDLE_INKS = dict(k=('rope', 0.0), l=('rope', 0.9), m=('rope', 0.64), d=('rope', 0.42))
TAIL = ((9, 14), (4.6, 17), (3.4, 23), (4.2, 27), (2.4, 30.5))
# how far apart its strands cross it
LAY = 4


def laid(length, thick, base):
    """A rope along its length: a round back, and the lay of its strands in slanted lines across it."""
    y, x = np.mgrid[0:thick, 0:length]
    round_ = np.interp(y / max(1, thick - 1), (0, 0.35, 1), (0.24, 0.1, -0.16))

    return np.clip(base + round_ - 0.26 * ((x + y) % LAY == 0), 0.12, 1)


def strand(out, points, thick, base=0.62):
    """A rope along a curve, its dark line on both sides of it."""
    share = np.linspace(0, 1, 500)
    line = along(points, share)
    run = np.hypot(*np.diff(line, axis=0, prepend=line[:1]).T).cumsum()
    y, x = np.mgrid[0:out.height, 0:out.width].astype(float)
    far = np.hypot(x[..., None] - line[:, 0], y[..., None] - line[:, 1])
    step, near = far.argmin(-1), far.min(-1)
    lit = np.where(x < line[step, 0], 0.16, -0.1)
    light = base + lit - 0.24 * (run[step].astype(int) % LAY == 0)

    return put(out, np.where(near <= thick / 2, light, np.where(near <= thick / 2 + 0.9, 0.0, np.nan)), 'rope')


def coil_hung():
    """Four long loops on a peg, bound three times round the neck, one end left hanging."""
    out = blank(20, 36)
    put(out, upright(log, 7, 36, seed=3), 'new_timber', 12, 0)
    strand(out, TAIL, 1.6)
    out.light[12:29, 14:18] = np.maximum(0.12, out.light[12:29, 14:18] - 0.26)
    peg = np.array([[0.95, 0.95, 0.9, 0.85, 0.8, 0.75, 0.7], [0.7] * 7, [0.45] * 7])
    put(out, ringed(np.pad(peg, 1, constant_values=np.nan)), 'new_timber', 5, 3)

    return lay(out, drawn(BUNDLE, BUNDLE_INKS), 1, 7)


# each turn of the coil from the ground up: where it starts and ends
TURNS = ((1, 26), (0, 25), (2, 27), (3, 24))


def coil():
    """Turn on turn, none quite over the next; the end comes off the top one, down across the others and
    away along the ground."""
    out = blank(36, 18)
    for i, (left, right) in enumerate(TURNS):
        face = laid(right - left, 5, 0.54 + 0.04 * i)
        face[[0, 0, -1, -1], [0, -1, 0, -1]] = np.nan
        put(out, ringed(face), 'rope', left, 13 - i * 4)

    return strand(out, ((18, 2), (23, 5), (25.4, 11), (28.6, 15.4), (34, 16)), 2)
