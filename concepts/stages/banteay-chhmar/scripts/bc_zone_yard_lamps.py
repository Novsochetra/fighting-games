"""The yard's lanterns: a small clay-red cage with a pitched roof, unlit (`-out`) and burning in four frames. On
a post of round timber, on a rope from a beam or a plank, or set down on the sand. Each waits to be lit until
a hero comes by, so what is drawn is the same lantern twice, never two lanterns.
"""
import numpy as np
from PIL import Image

from bc_zone_yard_tools import (CLOTH, FIRE, IRON, ROPE, TIMBER, beams, finished, laid_on, lashing, piece, ringed, rope, slack_rope,
                                tones_of)

CAGE = (13, 18)


def cage(frame=None):
    """The lantern itself; `frame` is one of its four flames, None is dark."""
    width, height = CAGE
    wood = tones_of(width, height)
    rows = np.arange(height)
    roof = {1: 1, 2: 3, 3: 4, 4: 5}
    for y, half in roof.items():
        wood[y, 6 - half:7 + half] = np.linspace(5.6, 3.0, half * 2 + 1)
    wood[5, 0:13] = np.linspace(6, 3.4, 13)
    wood[14:16, 1:12] = np.linspace(5, 2.6, 11)
    wood[16, 3:10] = 2.4
    for x, tone in ((2, 4.6), (6, 3.4), (10, 2.4)):
        wood[(rows > 5) & (rows < 14), x] = tone
    wood[0, 5:8] = 3.6

    pane = tones_of(width, height)
    pane[6:14, 3:10] = 1
    if frame is None:
        pane[6:9, 3:6] = 2.4
        pane[6:14, 6] = np.nan

        return piece((pane, IRON), (ringed(wood), TIMBER))

    glow = tones_of(width, height)
    glow[6:14, 3:10] = (2.6, 3.0, 2.4, 2.8)[frame]
    glow[7:13, 4:9] = 3.6
    lean, tall = ((0, 5), (1, 4), (0, 6), (-1, 5))[frame]
    glow[13 - tall:13, 6 + lean] = 5
    glow[15 - tall:13, 5:8] = 5
    wood[6:14, 6] = np.nan

    return piece((ringed(wood), TIMBER), (glow, FIRE))


def lantern_frames(base, spot):
    """The picture unlit, then its four frames; where its flame stands."""
    x, y = spot
    out = laid_on(base, (cage(), x, y))
    lit = [laid_on(base, (cage(frame), x, y)) for frame in range(4)]
    [out, *lit] = finished([out, *lit])

    return {'out': out, 'frames': lit, 'period': 7, 'lit': [[x + 6, y + 10]]}


def post(height, reach, seed, turned=False):
    """A round post in a heap of stones with one arm, its lantern on a short rope; a rag tied to it."""
    size = width, _ = (reach + 16, height)
    foot, arm = (8, reach + 8)
    wood = beams(size, [((foot, 2), (foot, height), 4, 3.6), ((foot - 5, 7), (arm + 3, 7), 4, 3.9), ((foot, 19), (foot + 12, 8), 3, 3.1)], seed)
    cords = tones_of(*size)
    lashing(cords, (foot - 3, 4, foot + 4, 10))
    lashing(cords, (foot - 2, height - 16, foot + 3, height - 12))
    rope(cords, [(arm, 5), (arm, 14)])
    rag = tones_of(*size)
    for step in range(9):
        rag[height - 30 + step, foot - 4 + step // 4:foot - 1 + step // 5] = 4 - step // 3
    base = piece((wood, TIMBER), (cords, ROPE), (ringed(rag), CLOTH))
    lamp = lantern_frames(base, (arm - 5, 13))

    return mirrored(lamp, width) if turned else lamp


def mirrored(lamp, width):
    turn = lambda picture: picture.transpose(Image.FLIP_LEFT_RIGHT)

    return {**lamp, 'out': turn(lamp['out']), 'frames': [turn(frame) for frame in lamp['frames']], 'lit': [[width - 1 - x, y] for x, y in lamp['lit']]}


def hanging(length):
    """On a rope from a beam over it."""
    size = (15, length + CAGE[1])
    cords = tones_of(*size)
    rope(cords, [(6, 0), (6, length)])

    return lantern_frames(piece((ringed(cords), ROPE)), (1, length))


def standing():
    """Set down on the ground, its carrying cord fallen over it."""
    size = (17, CAGE[1])
    cords = slack_rope(tones_of(*size), (2, 5), (14, 16), -3)

    return lantern_frames(piece((ringed(cords), ROPE)), (0, 0))


def pieces():
    return {
        'yd-lamp-post': post(58, 20, 3),
        'yd-lamp-post-b': post(48, 16, 13, turned=True),
        'yd-lantern-short': hanging(12),
        'yd-lantern-set': standing(),
    }
