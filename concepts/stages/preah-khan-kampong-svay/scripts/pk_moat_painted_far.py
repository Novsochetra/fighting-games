"""The far bank of the Lily Moat (the upper half of `moat/far-bank`): the row of ruined pillars, the last temple's wall with its
small stone guardians, and the low gate house whose door is open. All of it is `moat-scene`; what the serpent and its bridge hide
there is laid from other parts of the same wall, cut at its joints.

    ~/flux3-env/bin/python pk_moat_painted_far.py
"""
import numpy as np

from pk_moat_painted_keep import kept, lapped
from pk_moat_painted_scene import SHORE, WIDE, bank, scene
from pk_moat_painted_shown import shown
from pk_moat_painted_tones import FAR, graded
from pk_wall_painted_cut import LUMA, solid

# the layer: the painting's first column on it and how wide it is, the painting's first row of it
FIRST, LAYER, TOP = 88, 578, 72
# the rows of the trees, the upper wall with its guardians, the lower wall, and the pillars
TREES, UPPER, LOWER, PILLARS = (72, 101), (101, 124), (124, SHORE), (105, SHORE)
# pieces of the painting laid once more: rows, columns, the column they come to, how many rows lower. First what the
# hood hides of the upper wall, four guardians, then what the body hides of the lower one
BEHIND = [(UPPER, 121, 177, 179, 0), (UPPER, 104, 120, 235, 0), (UPPER, 119, 121, 251, 0),
          (LOWER, 262, 331, 84, 0), (LOWER, 262, 331, 153, 0), (LOWER, 270, 306, 222, 0)]
# then what the painting has no room for: the pillars at the left with other trees behind them, the wall at the right, and there the
# same trees turned over
ON = [(TREES, 96, 171, -80, 4), (PILLARS, 2, 61, -57, 0), (PILLARS, 2, 61, -116, 0),
      (UPPER, 103, 179, 384, 0), (UPPER, 121, 151, 460, 0), (LOWER, 262, 331, 384, 0), (LOWER, 262, 299, 453, 0)]
TURNED = [(TREES, 97, 179, 390, 0)]
# and in the notch between the pillars and the wall, where the sky burned brightest, one more crown behind both
NOTCH = ((90, 104), 11, 36, 62, 17)
# the guardians of the finished wall by the middle column of each
GUARDIANS = [92, 111, 131, 150, 169, 189, 208, 227, 243, 259, 277, 311, 327, 375, 392, 412, 431, 450, 470, 489]
# a pixel over the wall that is as light is no leaf but the gold behind it
GOLD = 128
TONES, COLOURS = 14, 72


def laid(on, part, piece):
    (top, below), first, past, at, lower = piece
    at += FIRST
    left, right = max(at, 0), min(at + past - first, LAYER)
    cut = part[top:below, first + left - at:first + right - at]
    place = on[top + lower:below + lower, left:right]
    empty = solid(cut) & ~solid(place)
    place[empty] = cut[empty]


def stone():
    """Trees, pillars, wall and gate house, whole, on the rows of the painting."""
    part = np.dstack([scene(), bank() * 255.0])
    part[SHORE:] = 0
    part[slice(*TREES), :330] *= (part[slice(*TREES), :330, :3] @ LUMA < GOLD)[..., None]

    on = np.zeros((SHORE, LAYER, 4))
    on[:, FIRST:FIRST + WIDE] = part[:SHORE]
    # the hood's own rim is still on the wall beside it
    on[UPPER[0]:UPPER[1], FIRST + 179:FIRST + 253] = 0
    for piece in BEHIND + ON:
        laid(on, part, piece)
    laid(on, part, NOTCH)
    for rows, first, past, at, lower in TURNED:
        laid(on, part[:, ::-1], (rows, WIDE - past, WIDE - first, at, lower))

    return on


def far():
    water = shown(LAYER, FIRST, [FIRST + column for column in GUARDIANS])

    return np.concatenate([graded(stone()[TOP:], FAR, TONES, rounds=0), water])


if __name__ == '__main__':
    kept('far-bank', lapped(far()), COLOURS, like=far())
