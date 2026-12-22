"""What stands in the Moat's near layer that no painting gave whole, laid brick by brick (`sp_mason.py`) and
hazed by the layer (`sp_layers_west_moat.py`) like the paintings beside it:

    ruin()       a broken shell of bare brick in the raiders' bamboo scaffold: its sunny side stepped by the
                 years, its other one teal and toothed brick by brick
    low_wall()   what is left of the landing's old wall, a few plain courses sunk in the grass
    watch_hut()  a watchman's thatched shelter on its posts on the far bank, his lamp lit in it
"""
import numpy as np
from PIL import Image

from sp_mason import COURSE, Look, Wall, rgb
from sp_mason_bricks import cored, edged, laid
from sp_mason_growth import moss
from sp_mason_wear import back_wall, cracked, crowned, putlogs, stained, steps, weathered

FACE = ['#24404a', '#2f4d57', '#4c4c54', '#69464a', '#84503f', '#a05c40', '#b9714c', '#cf8c5e', '#e0ab7c', '#f0cfa2']
CORE = ['#243c46', '#33474f', '#4c4448', '#65443f', '#7c4e3e', '#8e5b42', '#a4704e', '#ba8a60', '#cda47a', '#deb990']
SIDES = [(0.2, 0.98, 0.9), (0.6, 0.76, 0.6), (1.0, 0.3, 0.14)]
RED = ['#26404a', '#2f4851', '#4a4147', '#63403f', '#7a4a3e', '#94594a', '#ab6f58', '#c08c70', '#d3ab8a', '#e2c8a4']

WIDE, TALL = 40, 112
# rows gone from its top at each column, and px gone from its right side at each course from the foot
RUIN_TOP = [(0, 74), (2, 63), (5, 48), (7, 31), (9, 19), (11, 7), (14, 0), (18, 3), (21, 12), (24, 27), (27, 33), (30, 22), (32, 38), (35, 57)]
RUIN_SIDE = [0, 0, 1, 0, 2, 1, 1, 2, 1, 3, 2, 4, 3, 3, 5, 4, 4, 6, 5, 7, 6, 8, 7, 9]
RUIN_LEFT = [0, 0, 0, 1, 0, 1, 2, 1, 1, 2, 3, 2, 3, 4, 3, 5, 4, 6, 5, 7, 6, 8, 9, 11]


def look(face, seed):
    return Look(face=face, core=CORE, length=(6, 9), fade=0.12, uneven=0.7, seed=seed, sides=SIDES, down=SIDES)


def picture(values):
    return Image.fromarray(np.clip(values, 0, 255).round().astype(np.uint8), 'RGBA')


def worn_left(wall, gone):
    for y in range(wall.height):
        course = (wall.height - 1 - y) // COURSE
        wall.kind[y, :gone[min(course, len(gone) - 1)]] = 0


def tower():
    side = lambda y: WIDE - RUIN_SIDE[min((TALL - 1 - y) // COURSE, len(RUIN_SIDE) - 1)]
    wall = laid(Wall(look(FACE, 31), WIDE, TALL, side))
    cored(wall, {13: (12, 21), 12: (9, 23), 11: (11, 22), 10: (13, 19), 6: (22, 30), 5: (20, 31), 4: (23, 29)})

    weathered(wall, seed=4, depth=0.6)
    putlogs(wall, [(8, 8), (20, 15)])
    stained(wall, [(14, 40, 3, 26), (26, 52, 3, 30), (6, 70, 2, 24)])
    crowned(wall, steps(RUIN_TOP, WIDE))

    worn_left(wall, RUIN_LEFT)
    back_wall(wall, [(0, 112), (17, 16), (21, 5), (25, 9), (28, 17), (31, 112)], 31)
    cracked(wall, [(17, 14), (21, 38), (19, 52), (25, 74)])
    moss(wall, [(0, TALL - 1, 40, 6), (22, 74, 9, 3)], seed=5)

    return edged(wall.pixels(), lit=(132, 84, 66), dark=(44, 66, 74))


POLE = ['#e0cfa0', '#b89c6c', '#7c6a50', '#56605a']


def pole(out, foot, head, thick=3):
    """a straight stem of bamboo, its left side in the sun, a node every so often"""
    (x0, y0), (x1, y1) = foot, head
    long = max(abs(y1 - y0), abs(x1 - x0), 1)
    upright = abs(y1 - y0) >= abs(x1 - x0)
    for i in range(long + 1):
        x, y = round(x0 + (x1 - x0) * i / long), round(y0 + (y1 - y0) * i / long)
        for across in range(thick):
            tone = POLE[3] if i % 17 == 9 else POLE[min(2, across + (thick < 3))]
            row, column = (y, x + across) if upright else (y + across, x)
            if 0 <= row < out.shape[0] and 0 <= column < out.shape[1]:
                out[row, column] = (*rgb(tone), 255)


def lashed(out, x, y):
    for dy, dx, tone in [(-1, 0, 0), (0, 1, 1), (1, 2, 0), (-1, 2, 2), (1, 0, 2), (0, 3, 2)]:
        out[y + dy, x + dx] = (*rgb(POLE[tone]), 255)


def ruin():
    """the shell with one stage of poles round it: single stems and a crossed brace, nothing to climb"""
    out = np.zeros((TALL + 12, WIDE + 34, 4))
    foot, stage = TALL + 11, 58
    pole(out, (4, foot), (4, 26))
    pole(out, (WIDE + 24, foot), (WIDE + 23, 34))
    pole(out, (6, foot), (WIDE + 24, stage + 2), 2)

    wall = tower()
    solid = wall[..., 3] > 0

    top, left = foot + 1 - wall.shape[0], 14
    out[top:top + wall.shape[0], left:left + wall.shape[1]][solid] = wall[solid]
    pole(out, (0, stage), (WIDE + 31, stage), 3)
    pole(out, (12, foot), (12, stage - 8), 2)
    for x, y in ((4, stage), (WIDE + 23, stage + 1), (11, stage)):
        lashed(out, x, y)

    return picture(out)


LOW_WIDE, LOW_TALL = 74, 27
LOW_TOP = [(0, 21), (4, 16), (9, 11), (17, 6), (23, 9), (28, 2), (37, 5), (42, 11), (51, 8), (57, 15), (63, 13), (68, 20)]


def low_wall():
    wall = laid(Wall(look(RED, 12), LOW_WIDE, LOW_TALL, lambda y: LOW_WIDE - (y * 7 // COURSE) % 4))
    weathered(wall, seed=7, depth=0.8)
    stained(wall, [(20, 8, 3, 14), (45, 12, 3, 12)])
    crowned(wall, steps(LOW_TOP, LOW_WIDE))
    moss(wall, [(0, LOW_TALL - 1, 74, 7), (28, 6, 8, 3), (51, 12, 7, 2)], seed=3)

    return picture(edged(wall.pixels(), lit=(140, 92, 76), dark=(48, 70, 76)))


HUT = [
    '............ss..............',
    '.........sssSSs.............',
    '.......ssSStSSSss...........',
    '.....ssSSttSSSttttss........',
    '...ssSSttSSSttSttttdtt......',
    '..sSSttSSttSttttddttttdd....',
    '.sSttSSttSttttdttttdtttddd..',
    'sSttSStttttdtttttddtttdddddd',
    'SttStttdttttddtttdddtdddduDD',
    '.t.tddtd.ddddtdddd.dduuD.D..',
    '...p.dddddddddddddddddd.q...',
    '...p.klllhhhhhlllllkkkk.q...',
    '...p.llhhhwwwhhhlllkkkk.q...',
    '...p.lhhhwWWWwhhhlllkkk.q...',
    '...p.lhhwWWWWwwhhhllkkk.q...',
    '...p.lhhhwWWWwhhhhllkkk.q...',
    '...p.llhhhwwwhhhhlllkkk.q...',
    '...p.klllhhhhhlllllkkkk.q...',
    '.BBBBBBBBBBBBBbbbbbbbbbddd..',
    '...p.ddddddddddddddddd..q...',
    '...p....q.......p.......q...',
    '...p....q.......p.......q...',
    '...p....q.......p.......q...',
    '...p....q.......p.......q...',
    '...p....q.......p.......q...',
    '...p....q.......p.......q...',
    '...p....q.......p.......q...',
    '...p....q.......p.......q...',
    '...p....q.......p.......q...',
]
HUT_TONES = {
    's': '#ead9a4', 'S': '#cdb67c', 't': '#a8925e', 'd': '#6f6b50', 'u': '#54605a', 'D': '#46565a', 'p': '#c0a474', 'q': '#5c645a',
    'k': '#4a3a38', 'l': '#844a34', 'h': '#c8743a', 'w': '#ffb040', 'W': '#ffecc4', 'B': '#c89c64', 'b': '#806a4e',
}


def watch_hut():
    out = np.zeros((len(HUT), len(HUT[0]), 4))
    for y, line in enumerate(HUT):
        for x, mark in enumerate(line):
            if mark != '.':
                out[y, x] = (*rgb(HUT_TONES[mark]), 255)

    return picture(out)


if __name__ == '__main__':
    import sys
    look_at = Image.new('RGBA', (260, 130), (190, 214, 210, 255))
    for X, ONE in ((4, ruin()), (90, low_wall()), (180, watch_hut())):
        look_at.alpha_composite(ONE, (X, 128 - ONE.height))
    look_at.resize((1040, 520), 0).save(sys.argv[1])
