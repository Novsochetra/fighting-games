"""This morning's catch on the fishers' line: split, salted and hung up by the tail, each of its own length,
turning a little in the wind and never two of them together."""
import numpy as np

from bm_props_bits import cord
from bm_props_matter import blank, drawn, lay, painted

SIZE = (46, 26)
# the line's two ends on the picture: it is tied off at the stage's posts (bm_scene_crossing_fishers.py)
LINE = ((0, 1), (37, 5))
INKS = {'k': ('clay', 0.05), 'd': ('clay', 0.36), 'c': ('clay', 0.62), 's': ('straw', 0.7), 'w': ('straw', 0.98), 'g': ('iron', 0.5), 'h': ('iron', 0.8)}
LONG = ('k...k', 'kd.dk', '.kck.', '.ksk.', 'kcsdk', 'kcwsdk', 'kcwsdk', 'kcwsdk', 'kcwsdk', 'kcssdk', '.kcsk', '.kcdk', '.kck', '..k')
MID = ('k..k', 'kddk', '.kk.', 'kcsk', 'kswdk', 'kswdk', 'kswdk', 'kcsdk', '.kcdk', '.kck', '..k')
SILVER = ('k..k', 'kddk', '.kk.', 'kghk', 'kghhk', 'kghhk', 'kghgk', 'kggk', '.kgk', '..k')
# (which, its place along the line, how far it swings, on which beat)
HUNG = ((LONG, 3, 2.0, 0), (MID, 12, 1.6, 2), (SILVER, 19, 1.6, 1), (LONG, 27, 1.6, 3))
BEATS = 6


def swung(rows, lean):
    """Each row a little further down the wind than the one over it."""
    out = blank(12, len(rows))
    for number, row in enumerate(rows):
        lay(out, drawn((row,), INKS), 3 + round(lean * number / len(rows)), number)

    return out


def catch(beat):
    out = blank(*SIZE)
    cord(out, *LINE)
    (left, top), (right, foot) = LINE
    for rows, x, reach, own in HUNG:
        lean = reach * np.sin((beat + own) * 2 * np.pi / BEATS)
        lay(out, swung(rows, lean), x - 3, round(top + (foot - top) * (x + 2 - left) / (right - left)) + 1)

    return painted(out, 'moat')


def catch_frames():
    return [catch(beat) for beat in range(BEATS)]
