"""Light on and in Neak Pean's water, all of it added onto the game's picture ('lighter'), so black
adds nothing. The threads follow the paintings fx-caustics and fx-caustics-b, pulled level and torn; the
glints are strokes of the painted net of light under the surface of `i-deep`, with the painter's own broken ends.

    caustics-0..7       256 x 64  on the face of whatever stands in the water, row 0 under the line
    caustics-bed-0..7   256 x 6   along the top of a bed, row 0 just over it
    glints-0..3         512 x 24  the sun broken on the water's face, gold; row 0 is its far edge
    glints-pale-0..3    512 x 24  the same of a pale sky
"""
from functools import lru_cache

import numpy as np

from np_art import painting
from np_small_cut import REWORK
from np_water_tools import FRAMES, looped, picture

NET = (256, 64)
NET_FRAMES = 8
CAST = (84, 112, 88)


def threads(turn, seed, size, grain):
    """Thin wandering threads of light, 1 on a thread and 0 off it, broken into short pieces: where a
    slow noise crosses nought, kept only in patches, so they never close into a mesh. They tile both
    ways and are back where they began after a turn."""
    shape = size[::-1]
    across, down = grain
    crossing = np.abs(looped(shape, across, down, seed, turn))
    steep = np.hypot(*np.gradient(looped(shape, across, down, seed, turn))) + 0.02
    thin = np.interp(crossing / steep, [0.3, 0.95], [1, 0])
    patch = np.interp(looped(shape, across * 1.1, down * 1.7, seed + 5, turn), [0.05, 0.5], [0, 1])

    return thin * patch


def lit(strength, cast=CAST, levels=4):
    share = np.ceil(np.clip(strength, 0, 1) * levels - 0.35).clip(0, levels) / levels
    colours = np.array(cast, float) * share[..., None]

    return picture(np.dstack([colours, np.where(share > 0, 255, 0)]))


def net(frame, seed=81):
    """On an upright face: few and soft, strongest a little under the line and gone where it is deep."""
    lines = threads(frame / NET_FRAMES, seed, NET, (21, 3.4))
    fade = np.interp(np.arange(NET[1]), [0, 4, 10, 26], [0.26, 0.5, 0.32, 0])[:, None]

    return lit(lines * fade)


def bed(frame, seed=91):
    """The same light where it lies along a bed: level runs, brightest on its edge."""
    lines = threads(frame / NET_FRAMES, seed, (256, 48), (20, 6))
    rows = np.maximum(lines[6::4], lines[5::4][: len(lines[6::4])])[:6]
    fade = np.array([0.45, 0.8, 0.6, 0.4, 0.26, 0.12])[:, None]

    return lit(rows * fade)


def light_over(rows):
    """How much lighter than the water round it each pixel of some painted rows is."""
    light = rows[..., :3] @ np.array([0.3, 0.59, 0.11])

    return np.maximum(light - np.median(light), 0) * (rows[..., 3] > 0)


@lru_cache
def strokes():
    """Short bent strokes of light out of the painted net, each as light as the painter has it, where it is thin
    enough to be a stroke and no patch."""
    painted = np.asarray(painting(str(REWORK / 'i-deep.png'), width=384, colours=32)).astype(float)
    found = {}
    for top in NET_TOPS:
        light = light_over(painted[top:top + NET_ROWS])
        light[light < THIN] = 0
        for row, column in np.ndindex(NET_ROWS - 1, 384 - STROKE):
            one = light[row:row + 2, column:column + STROKE]
            if one.any(1).all() and (one > 0).sum() in STROKES and not one[:, [0, 1, -1]].any():
                found[top, row, column // STROKE] = one / BRIGHT

    return [turned for one in found.values() for turned in (one, one[:, ::-1])]


def glitter(frame, tone, seed, width=512, height=24):
    """A few of those strokes, thick at the far edge and none deeper than the sun gets, each lighting up
    and going out in its own time."""
    rng = np.random.default_rng(seed)
    light = np.zeros((height, width))
    for place in range(GLINTS):
        stroke = strokes()[int(rng.integers(len(strokes())))]
        x, row = int((place + rng.random() * 0.8) * width / GLINTS), int(rng.random() ** 1.6 * DEEPEST)
        shine = max(0, np.cos(2 * np.pi * (frame / FRAMES + rng.integers(FRAMES) / FRAMES + 0.05)))
        tall, wide = stroke.shape
        at = np.ix_(range(row, row + tall), np.arange(x, x + wide) % width)
        light[at] = np.maximum(light[at], stroke * (0.55 + 0.45 * shine) * (shine > 0.2))

    return lit(light, tone, levels=3)


# the rows the painted net lies on in its two looks, what counts as a thread of it, how light its lightest
# is, how many columns a stroke may lie in with one clear at each side, and of how many pixels it is
NET_TOPS, NET_ROWS, THIN, BRIGHT, STROKE, STROKES = (44, 142), 10, 30, 110, 10, range(4, 10)
# how many of them in a strip, and the last row one begins on
GLINTS, DEEPEST = 15, 7
GOLD, PALE = (190, 158, 98), (104, 140, 122)


def build():
    out = {}
    for frame in range(NET_FRAMES):
        out[f'caustics-{frame}'] = net(frame)
        out[f'caustics-bed-{frame}'] = bed(frame)

    for frame in range(FRAMES):
        out[f'glints-{frame}'] = glitter(frame, GOLD, 101)
        out[f'glints-pale-{frame}'] = glitter(frame, PALE, 102)

    return out


