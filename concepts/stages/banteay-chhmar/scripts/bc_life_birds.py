"""The birds of Banteay Chhmar, all heading right.

    fx/bc-egret-0..7, -glide        34 x 34  an egret on the wing, near: eight beats and a glide
    fx/bc-egret-mid-0..7, -glide    26 x 26  the same on a plane behind the road
    fx/bc-egret-far-0..7, -glide    18 x 18  the same far off
    fx/bc-egret-stand-0..2          ~19 x 29 standing, looking round, fishing
    fx/bc-egret-step-0..3           ~19 x 29 stalking: one foot lifted and set down, then the other
    fx/bc-swallow-0..3              8 x 9    the wing up, level, down, level
    fx/bc-dove-0..7                 22 x 22  a brown dove on the wing
    fx/bc-dusk-0..7                 18 x 18  a dark bird against the evening sky
    fx/bc-roost-0..3                9 x 10   a small bird asleep on a rail: breathing, one head up
    fx/bc-nightbird-0..3            14 x 8   an owl gliding, seen as it banks
    fx/bc-rail-0..3                 52 x 26  five asleep in a row on an old rail, one waking

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python bc_life_birds.py
"""
import numpy as np
from PIL import Image

import bc_stands as stands
from bc_life_tools import blank, dot, framed, keep, rows
from bc_wings import BEAT, DOVE, DUSK, GLIDE, flying

MID = {'scale': 0.72, 'size': (26, 26), 'origin': (14, 15)}
FAR = {'scale': 0.5, 'size': (18, 18), 'origin': (10, 10), 'line': False}
SMALL = {'scale': 0.56, 'size': (22, 22), 'origin': (12, 12), 'inks': DOVE}


def beats(name, look, glide=True):
    out = {f'{name}-{i}': flying(pose, **look) for i, pose in enumerate(BEAT)}
    if glide:
        out[f'{name}-glide'] = flying(GLIDE, **look)

    return out


def stepping(lift, forward):
    """The standing egret with one foot taken up and put down ahead: only its legs are redrawn."""
    bird = np.asarray(stands.upright()).copy()
    feet = len(stands.FEET)
    knee = len(bird) - feet
    bird[knee:] = 0
    ink = (60, 76, 78, 255)
    for row in range(feet):
        bird[knee + row, 9] = ink

    end = feet - 1 - lift
    for row in range(end + 1):
        bend = round(forward * (row / max(1, end)) - (2 if lift and row == end // 2 else 0))
        bird[knee + row, 7 + bend] = ink

    bird[len(bird) - 1, 10] = ink
    bird[knee + end, min(bird.shape[1] - 1, 8 + forward)] = ink

    return Image.fromarray(bird)


SWALLOW_INKS = {'b': (48, 72, 92), 'w': (78, 108, 128), 'l': (214, 210, 188), 'r': (188, 92, 52), 'k': (40, 58, 74)}
SWALLOW = [
    ['..w.....', '..ww....', '...ww...', 'b..wwbb.', '.bbbbbbk', '..bllr..', 'b.......', '........', '........'],
    ['........', '........', '........', 'b.wwwbb.', '.bbbbbbk', '..bllr..', 'b.......', '........', '........'],
    ['........', '........', '........', 'b...bbb.', '.bbbbbbk', '..wwlr..', 'b.ww....', '..w.....', '........'],
]

ROOST_INKS = {'O': (36, 42, 48), 'b': (112, 96, 86), 'd': (78, 68, 68), 'l': (178, 160, 132), 'e': (24, 26, 30),
              'y': (216, 160, 74), 'f': (52, 48, 50)}
ASLEEP = ['.........', '.........', '..OOOO...', '.ObbbbO..', 'ObbddbbO.', 'ObdddbbbO', 'OddllbbbO',
          '.OllllbO.', '..OOOOO..', '...f.f...']
BREATHES = ['.........', '.........', '..OOOOO..', '.ObbbbbO.', 'ObbddbbbO', 'ObdddbbbO', 'OddllbbbO',
            '.OllllbO.', '..OOOOO..', '...f.f...']
WAKES = ['....OOO..', '...ObebO.', '...ObbbyO', '..ObbbO..', '.ObddbbO.', 'ObdddbbO.', 'OddllbbO.',
         '.OllllbO.', '..OOOOO..', '...f.f...']


def owl():
    inks = {'O': (30, 36, 46), 'b': (104, 98, 92), 'd': (72, 70, 72), 'l': (186, 178, 152), 'y': (240, 190, 70)}
    poses = [
        ['.OO.........OO', 'OddO.......OddO', '.OddOOOOOOOddO.', '..OdbblllbbdO..', '...ObyblbybO...',
         '....ObblbbO....', '.....OOOOO.....', '...............'],
        ['...............', 'OOO.........OOO', 'OdddOOOOOOOdddO', '.OOdbblllbbdOO.', '...ObyblbybO...',
         '....ObblbbO....', '.....OOOOO.....', '...............'],
        ['...............', '...............', '....OOOOOOO....', '.OOdbblllbbdOO.', 'OdddbyblbybdddO',
         'OOO.ObblbbO.OOO', '.....OOOOO.....', '...............'],
    ]

    return [rows(pose, inks) for pose in (poses[0], poses[1], poses[2], poses[1])]


# the scaffold's old handrail, lashed with vine, where small birds roost in a row for the false night
RAIL_INKS = {'O': (26, 34, 40), 'w': (108, 88, 66), 'l': (158, 132, 92), 'd': (68, 58, 52), 'v': (64, 96, 62)}


def rail(frame):
    """Four asleep and close, one a little apart; they breathe out of step and one lifts its head."""
    canvas = blank(52, 26)
    sags = lambda x: round(np.sin(np.pi * x / 51))
    for x in (4, 46):
        for row in range(11, 26):
            for dx, key in enumerate('OldO'):
                dot(canvas, x + dx - 1, row, RAIL_INKS[key])

    for x in range(52):
        for row, key in enumerate('OlwdO'):
            dot(canvas, x, 9 + sags(x) + row, RAIL_INKS[key])
        if 2 < x < 50 and (x // 3) % 6 == 2:
            dot(canvas, x, 14 + sags(x), RAIL_INKS['v'])
            dot(canvas, x, 15 + sags(x), RAIL_INKS['v'])

    out = Image.fromarray(canvas)
    poses = [rows(pose, ROOST_INKS) for pose in (ASLEEP, BREATHES, WAKES)]
    for i, x in enumerate((7, 15, 23, 31, 41)):
        pose = poses[2] if i == 3 and frame == 3 else poses[(frame + i) % 4 // 2]
        out.alpha_composite(pose, (x - 3, sags(x + 2)))

    return out


def build():
    swallows = [rows(pose, SWALLOW_INKS) for pose in (*SWALLOW, SWALLOW[1])]
    standing = [stands.upright(), stands.looking(), stands.fishing()]
    steps = [stands.upright(), stepping(3, 2), stepping(0, 4), stepping(3, 1)]

    return {
        **beats('bc-egret', {}),
        **beats('bc-egret-mid', MID),
        **beats('bc-egret-far', FAR),
        **framed('bc-egret-stand', standing),
        **framed('bc-egret-step', steps),
        **framed('bc-swallow', swallows),
        **beats('bc-dove', SMALL, glide=False),
        **beats('bc-dusk', {**FAR, 'inks': DUSK}, glide=False),
        **framed('bc-roost', [rows(pose, ROOST_INKS) for pose in (ASLEEP, BREATHES, ASLEEP, WAKES)]),
        **framed('bc-nightbird', owl()),
        **framed('bc-rail', [rail(frame) for frame in range(4)]),
    }


if __name__ == '__main__':
    keep(build())
