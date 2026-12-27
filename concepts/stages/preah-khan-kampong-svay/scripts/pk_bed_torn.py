"""Mud broken off along its own cracks: a texture and two masks in, what must stay and what must go, and the edge
between them runs where the painter drew a crack, so every clod at an edge is whole.
"""
from collections import deque

import numpy as np

from pk_bed_quilt import taken
from pk_sheet import light, solid
from pk_sheet_stones import SHADE, SUN, is_dark, mixed

# the painter's own line in the bed's colours, a little softer than a block's joint
LINE_INK = (28, 36, 43)
# a pixel lighter than this costs the edge something to run through
CRACK = 52


def patches(mask):
    """What hangs together in a mask by its sides: each patch as rows and columns."""
    left_over, found = mask.copy(), []
    for start in zip(*np.nonzero(mask)):
        if not left_over[start]:
            continue
        left_over[start] = False
        queue, patch = deque([start]), [start]
        while queue:
            y, x = queue.popleft()
            for at in ((y + 1, x), (y - 1, x), (y, x + 1), (y, x - 1)):
                if 0 <= at[0] < mask.shape[0] and 0 <= at[1] < mask.shape[1] and left_over[at]:
                    left_over[at] = False
                    queue.append(at)
                    patch.append(at)
        found.append(tuple(np.array(patch).T))

    return found


def tidied(keep, least=14):
    """No crumb hanging alone and no pinhole."""
    out = keep.copy()
    for value in (True, False):
        for patch in patches(out == value):
            if len(patch[0]) < least:
                out[patch] = not value

    return out


def torn(texture, stays, goes):
    cost = np.where(solid(texture), np.clip(light(texture) - CRACK, 0, 60), 0)

    return tidied(~taken(cost, stays & ~goes, goes))


def beside(keep, steps):
    padded = np.pad(keep, 1)

    return np.logical_or.reduce([np.roll(padded, step, (0, 1))[1:-1, 1:-1] for step in steps])


def lined(texture, keep, air=None, ink=LINE_INK):
    """What stays, with the line of the drawing round it. `air`: the side that looks at the sky. The other side lies
    on more mud, where a line would draw a box: there only the painter's own cracks show."""
    out = np.where(keep[..., None], texture, 0)
    line = beside(keep, ((0, 1), (0, -1), (1, 0), (-1, 0))) & ~keep
    out[line if air is None else line & air] = [*ink, 255]

    return out


def edge_lit(piece, keep, sun=0.55, shade=0.4, facing='lrd'):
    """The sun on the edges that look right, dusk on those that look left or down; only on those that face the air."""
    rock, gone = keep & ~is_dark(piece), ~keep
    # beyond the picture lies more of the same mud
    looks = lambda down, across: rock & np.roll(np.pad(gone, 2), (down, across), (0, 1))[2:-2, 2:-2]
    out = piece
    for hand, step, colour, share in (('r', (0, -1), SUN, sun), ('r', (0, -2), SUN, sun / 3), ('l', (0, 1), SHADE, shade), ('d', (-1, 0), SHADE, shade)):
        out = mixed(out, looks(*step), colour, share) if hand in facing else out

    return out


def dents(face, deepest=3, joints=0):
    """How far the air reaches in at each row of a face that looks left: a clod is rounded off where a crack comes
    out. With `joints`, also where each cell of the drawer ends, so that any cell meets any other."""
    cracked = np.flatnonzero((light(face[:, :7]) < 60).sum(1) >= 3)
    out = []
    for y in range(len(face)):
        reach = min((abs(y - at) for at in cracked), default=9)
        joint = min(y % joints, joints - 1 - y % joints) if joints else 9
        out.append(max(deepest - reach, 2 - joint, 0))

    return np.array(out)
