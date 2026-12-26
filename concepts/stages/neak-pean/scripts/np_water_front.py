"""The water at the foot of every screen, cut from paintings: dark, still, seen into only a little.

    [look-]flood-0..3         384 x 104  behind the road: from row 8 its face, from row 14 its body
    [look-]flood-back-0..3    384 x 26   the far water before the near scenery's feet
    [look-]clear-depth-0      384 x 104  before everything: the same body, thicker row by row
    [look-]clear-shore-0      384 x 104  the same where only some twenty rows of it show

The body is the clear lake of `i-deep`, its stones left out (what lies in the water is laid by the game,
np_small_bed.py); the face is the dark near half of `np-water-plane-b`. The line is np_water_line.py's.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python np_water_front.py
"""
import numpy as np

import np_water_line
from np_art import painting
from np_small_cut import REWORK
from np_water_looks import FAR, LOOKS, SHARES
from np_water_ring import light_of, ring, toned
from np_water_tools import FRAMES, keep_all, long_runs, picture, wavy

WIDTH, HEIGHT = 384, 104
# where the far edge of the face lies in its strip, and how many rows of it show before the line
EDGE, FACE = 8, 6
# the two looks of the lake in the painting: the row under its surface, and the rows down to the bed
LOOKS_AT, CLEAR_ROWS = (44, 142), 60
# columns bare of stones from the lake's surface to its bed, and the row the highest stone reaches
BARE, WHOLE, STONES = slice(120, 204), slice(8, 376), 19
# the rows of the net of light under the surface: the line takes a little of it, the body none
NET = 6
# the dark near half of the painted plane
PLANE_ROWS = slice(98, 126)


def lake(turn):
    """The painted lake without what stands in it, its surface on row 0, joined to itself sideways."""
    pixels = np.asarray(painting(str(REWORK / 'i-deep.png'), width=WIDTH, colours=32)).astype(float)
    top = LOOKS_AT[turn]
    upper = ring(pixels[top : top + STONES, WHOLE, :3], WIDTH)
    lower = ring(pixels[top + STONES : top + CLEAR_ROWS, BARE, :3], WIDTH)

    return np.concatenate([upper, lower])


def body(look, turn):
    """The lake from its line down to its deep, where it is one colour for whatever lies far below."""
    seen = lake(turn)
    seen[:NET] = np.roll(seen[NET : 2 * NET], 97, 1)
    deep = np.repeat(seen[-8:].mean((0, 1))[None, None], HEIGHT - CLEAR_ROWS, 0).repeat(WIDTH, 1)
    whole = np.concatenate([seen, deep])

    return toned(whole, LOOKS[look]['body'])


def patches(frame, seed):
    """Which stretches of the still water have changed to their second look: half of them at a time."""
    lies = wavy((1, WIDTH), 60, 1, seed)[0]

    return [np.zeros(WIDTH, bool), lies > 0, np.ones(WIDTH, bool), lies <= 0][frame]


def body_at(look, frame):
    second = patches(frame, 23)[None, :, None]

    return np.where(second, body(look, 1), body(look, 0))


def plane():
    pixels = np.asarray(painting('water-plane-b', keyed=False)).astype(float)[PLANE_ROWS, :, :3]

    return ring(pixels, WIDTH)


def torn(rows, seed, closing):
    """Water that comes up out of the painted lake behind it: no edge, only strokes that close up."""
    height = len(rows)
    lies = wavy((height, WIDTH), 30, 0.9, seed)
    bar = np.interp(np.arange(height)[:, None], [0, closing * 0.4, closing, closing + 1], [1.1, 0.5, -0.5, -9])

    return np.where(long_runs(lies > bar, 5), 255, 0)


def flood(look, frame):
    out = np.zeros((HEIGHT, WIDTH, 4))
    face = toned(plane()[:FACE], LOOKS[look]['face'])
    out[EDGE : EDGE + FACE, :, :3] = face
    out[EDGE : EDGE + FACE, :, 3] = torn(face, 41, 4)
    out[EDGE + FACE :, :, :3] = body_at(look, frame)[: HEIGHT - EDGE - FACE]
    out[EDGE + FACE :, :, 3] = 255
    out[-1, :, :3] = out[-1, :, :3].mean(0)

    return picture(out)


def far(look):
    rows = toned(plane()[:26], FAR[look])
    alpha = torn(rows, 47, 11)

    return picture(np.dstack([rows, alpha]))


def thickened(look, sheet):
    """The body before all that stands in the water: a hint of it under the line, more of it row by
    row. Its steps follow the painter's own light and dark, so none is ruled across the screen."""
    colours = body(look, 0)
    light = light_of(colours) - light_of(colours).mean(1, keepdims=True)
    places, shares = zip(*SHARES[look][sheet])
    rows = np.arange(HEIGHT)[:, None]
    lies = wavy((HEIGHT, WIDTH), 34, 2.6, 61) * 2.4 - light * 0.15
    share = np.interp(np.clip(rows + lies, 0, HEIGHT), places, shares)
    share = np.round(share * 14) / 14
    share[-1] = shares[-1]
    share[rows < np_water_line.stands()] = 0
    colours[-1] = colours[-1].mean(0)

    return picture(np.dstack([colours, share * 255]))


def build():
    out = {}
    for look in LOOKS:
        start = np_water_line.start_of(look)
        for sheet in ('clear-depth', 'clear-shore'):
            out[f'{start}{sheet}-0'] = thickened(look, sheet)

        for frame in range(FRAMES):
            out[f'{start}flood-{frame}'] = flood(look, frame)
            if look in FAR:
                out[f'{start}flood-back-{frame}'] = far(look)

    return {**out, **np_water_line.build()}


if __name__ == '__main__':
    print(len(keep_all(build())), 'sheets')
