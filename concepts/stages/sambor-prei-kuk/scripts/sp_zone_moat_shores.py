"""The two timbers that hold up the moat's leaning shell, each its own strip of three frames: standing in the
water, knocked loose, afloat (`shores` of the shell in sambor-prei-kuk-topples.js):

    topples/sp-moat-timber.png    the far one, a long trunk with its bark off, bowed under what it bears
                                  (afloat: sp_zone_moat_afloat.py)
    topples/sp-moat-bamboo.png    the near one, two stout bamboos roped together
                                  (afloat: sp_zone_moat_bamboo_afloat.py)

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_moat_shores.py [--look]
"""
import sys
from typing import NamedTuple

import numpy as np
from PIL import Image

from sp_zone_moat_afloat import afloat
from sp_zone_moat_bamboo_afloat import bamboos_afloat
from sp_zone_moat_lib import GAME, rgb

# from the shaded side to the lit one
TIMBER = ['#2c363c', '#4c4744', '#6a5a4c', '#8a745a', '#ac926c', '#d0b88a']
BAMBOO = ['#33413f', '#5e5438', '#8a7442', '#b09450', '#ceb46c', '#e8d498']
ROPE = ['#4a3c30', '#9c8258', '#dcc896']
WET, RING = '#24404a', '#cfe0c0'
# the water stands this many rows over the floor the timber's foot is on, and wets it this much higher
WATER, SOAKED = 7, 6


class Pole(NamedTuple):
    foot: tuple
    head: tuple
    # how far its middle hangs under the straight line, and how thick it is at foot and head
    bow: float
    thick: tuple
    ramp: list
    seed: int
    knots: tuple = ()
    joints: int = 0


def across(pole, shape):
    """for each pixel how far along the pole it is, and how far off its middle: under 0 the side that looks up"""
    yy, xx = np.mgrid[0:shape[0], 0:shape[1]] + 0.5
    foot, head = np.array(pole.foot, float), np.array(pole.head, float)
    long = np.hypot(*(head - foot))
    way = (head - foot) / long
    side = np.array((-way[1], way[0])) * (1 if way[0] > 0 else -1)
    along = (xx - foot[0]) * way[0] + (yy - foot[1]) * way[1]
    share = np.clip(along / long, 0, 1)
    off = (xx - foot[0]) * side[0] + (yy - foot[1]) * side[1] - pole.bow * 4 * share * (1 - share)

    return along, off, long


def grained(pole, along, band):
    """long streaks of bark, a step up or down off its round shade"""
    rng = np.random.default_rng(pole.seed)
    streaks = rng.choice([-1, 0, 0, 0, 0, 0, 1], size=(64, 9))
    row = np.clip((along + band * 5) // 14, 0, 63).astype(int)

    return streaks[row, np.clip(band, 0, 8).astype(int)]


def tones_of(pole, along, off, long):
    half = np.interp(along, (0, long), pole.thick) / 2
    band = np.floor((off / half + 1) * half)
    # one tone for a whole row of it, as a shade that changes between two rows comes out as a chequer
    step = np.rint(np.interp((band + 0.5) / half - 1, (-1, -0.45, 0.1, 0.6, 1), (4, 4, 3, 2, 0.6)))
    if pole.joints:
        ring = np.floor(along + pole.seed * 3) % pole.joints
        step = step + (ring == 0) * 1.2 - (ring == 1) * 1.6
    else:
        step = step + grained(pole, along, band)

    for at, where in pole.knots:
        away = np.hypot((along - at) / 1.5, off - where * half)
        step = np.where(away < 1.1, 0.4, np.where(away < 2.2, np.maximum(step, 4), step))

    return np.clip(np.rint(step), 0, 5).astype(int), (along >= 0) & (along <= long) & (np.abs(off) <= half)


def lay(values, pole):
    along, off, long = across(pole, values.shape[:2])
    steps, solid = tones_of(pole, along, off, long)
    ramp = np.array([rgb(tone) for tone in pole.ramp], float)
    values[solid, :3] = ramp[steps[solid]]
    values[solid, 3] = 255

    # the pale wood of its sawn head
    sawn = solid & (along > long - 1.6)
    values[sawn, :3] = np.where(off[sawn, None] < 0, ramp[5], ramp[3])

    # an edge only where it is in its own shade
    under = np.zeros_like(solid)
    under[1:] = solid[:-1]
    edge = under & ~solid & (values[..., 3] == 0)
    values[edge] = (*ramp[0], 255)


def roped(values, poles, at, turns=4):
    """turns of rope round all of them at `at` along the first, the end of it hanging"""
    lines = [across(pole, values.shape[:2]) for pole in poles]
    solid = values[..., 3] == 255
    along = lines[0][0]
    near = np.min([np.abs(off) for _, off, _ in lines], axis=0) < 5
    for turn in range(turns):
        row = solid & near & (np.floor(along - at) == turn * 2)
        values[row, :3] = rgb(ROPE[2])
        gap = solid & near & (np.floor(along - at) == turn * 2 + 1)
        values[gap, :3] = rgb(ROPE[1] if turn % 2 else ROPE[0])

    ys, xs = np.nonzero(solid & near & (np.floor(along - at) == 0))
    x, y = int(xs[ys.argmax()]), int(ys.max())
    for down in range(1, min(8, values.shape[0] - y)):
        values[y + down, x - (down > 4)] = (*rgb(ROPE[2 if down % 3 else 1]), 255)


def cleat(values, head, tall):
    """the board between its head and the brick, leaning as the shell does"""
    x, y = round(head[0]) + 1, round(head[1]) + 1
    for row in range(tall):
        left = x - 3 + round((tall / 2 - row) * 0.12)
        for column in range(4):
            tone = 4 if row == 0 else (3, 3, 2, 1)[column] - ((row * 3 + column) % 7 == 0)
            values[y - tall // 2 + row, left + column] = (*rgb(TIMBER[tone]), 255)

    values[y - tall // 2 + 2, x - 2] = (*rgb(TIMBER[0]), 255)


def soaked(values, line):
    """dark and cool over the water by a ragged drip line, and the ring the water makes round it"""
    solid = values[..., 3] == 255
    for x in np.nonzero(solid[line - SOAKED:].any(axis=0))[0]:
        top = line - SOAKED + (0, 1, -2, 0, 2, -1, 1)[x % 7]
        for y in range(top, values.shape[0]):
            if solid[y, x]:
                values[y, x, :3] = values[y, x, :3] * 0.52 + np.array(rgb(WET)) * 0.42

    edge = np.nonzero(solid[line - 1])[0]
    if len(edge):
        for x in (*range(edge[0] - 4, edge[0]), *range(edge[-1] + 1, edge[-1] + 5)):
            if 0 <= x < values.shape[1]:
                values[line - 1, x] = (*rgb(RING), 255)


def turned(pole, foot, head, bow=0):
    return pole._replace(foot=foot, head=head, bow=bow)


def strip(size, foot, frames):
    """`frames` as (poles, where they are roped, whether a cleat is at the head)"""
    out = []
    for poles, rope, cleated in frames:
        values = np.zeros((size[1], size[0], 4))
        if cleated:
            cleat(values, poles[0].head, 11)

        for pole in poles:
            lay(values, pole)

        for at in rope:
            roped(values, poles, at)

        soaked(values, foot[1] - WATER)
        out.append(values)

    return Image.fromarray(np.clip(np.hstack(out), 0, 255).round().astype(np.uint8), 'RGBA')


def with_last(upright, down):
    """the two frames it stands in, then the one it lies in"""
    values = np.hstack([np.asarray(upright), down.astype(np.uint8)])

    return Image.fromarray(values, 'RGBA')


def timber():
    size, (x, y) = (152, 134), (84, 128)
    pole = Pole((x, y - 2), (x - 74, y - 113), 3.2, (9, 7), TIMBER, 5, knots=((52, 0.1), (93, -0.25)))
    loose = turned(pole, (x + 12, y - 4), (x - 78, y - 86), 1.5)
    upright = strip(size, (x, y), [((pole,), (112,), True), ((loose,), (104,), False)])

    return with_last(upright, afloat(*size)), size, (x, y)


def bamboo():
    size, (x, y) = (96, 84), (54, 78)

    def pair(foot, head, bow):
        near = Pole(foot, head, bow, (4.6, 4), BAMBOO, 3, joints=13)
        far = Pole((foot[0] - 5, foot[1]), (head[0] - 1, head[1] + 7), bow, (4.4, 4), BAMBOO, 6, joints=11)

        return far, near

    stood, loose = pair((x + 2, y - 2), (x - 39, y - 60), 1.6), pair((x + 12, y - 4), (x - 44, y - 40), 0.8)
    upright = strip(size, (x, y), [(stood, (18, 52), False), (loose, (18, 50), False)])

    return with_last(upright, bamboos_afloat(*size)), size, (x, y)


if __name__ == '__main__':
    for name, made in (('sp-moat-timber', timber), ('sp-moat-bamboo', bamboo)):
        image, frame, foot = made()
        if '--look' not in sys.argv:
            image.save(GAME / f'topples/{name}.png', optimize=True)
        print(f'{name}: frame {frame}, foot {foot}, {len(image.getcolors(4096))} colours')
