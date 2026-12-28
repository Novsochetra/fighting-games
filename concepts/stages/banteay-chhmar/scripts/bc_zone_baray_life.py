"""The small lives of the Dry Baray at their true size beside a hero of 30 w: hens no higher than his shin, chicks,
mynas, a kite over the plain, an ox cart far off on it.
"""
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from bc_dress_morning_tools import blank, drawn, finished, hexed, lined, mirrored, sized, stack
from bc_fit import toward

DRESS = Path(__file__).resolve().parents[4] / 'apps/web/games/steel-and-dust-2/assets/backdrops/banteay-chhmar/dress'
HEN = {'d': '#33231f', 'b': '#7c4028', 'B': '#aa6236', 'R': '#c83a28', 'k': '#17141a', 'y': '#c89040', 'Y': '#e8b850'}
GREY = {**HEN, 'd': '#3c4448', 'b': '#7c8480', 'B': '#aab0a4'}
CREAM = {**HEN, 'd': '#a08660', 'b': '#d8c498', 'B': '#f2e6c4'}
BODY = ('.dddb.bbb...', '.dbbbbbbb...', '..bBBbbbb...', '..bBBBbb....', '...bbbb.....')
UPRIGHT = ('........RR..', '.d.....bbk..', '.dd....bbYy.')
LEGS = (('....y.y.....', '....y.yy....'), ('...y...y....', '...yy..yy...'))
PECK = ('............', '.d..........', '.dd.........', '.dddbbb.....', '.dbbbbbb....', '..bBBbbbb...', '..bBBBbbbb..',
        '...bbbb.bbR.', '....y.y..bk.', '....y.yy..Yy')
LIFT = ('.........RR.', '.d......bbk.', '.dd.....bbYy', '.dddb.bbb...', '.dbbbbbbb...', '..bBBbbbb...', '..bBBBbb....',
        '...bbbb.....', '....yy......', '.....y......')


def hens(inks):
    """Walks, steps, pecks, stands on one leg: the frames `hen` of the air plays."""
    rows = ((*UPRIGHT, *BODY, *LEGS[0]), (*UPRIGHT, *BODY, *LEGS[1]), PECK, LIFT)

    return [finished(drawn(row, inks)) for row in rows]


CHICK = {'y': '#f0c850', 'Y': '#fff0a0', 'o': '#d07828', 'k': '#2a2020'}


def chicks():
    """Two of them, that run and pick."""
    up, down = ('..yk.', 'yYyyo', 'yyyy.', '.o.o.'), ('.....', 'yYy..', 'yyyyk', '.o.oo')

    return [finished(stack(14, 5, [(drawn(first, CHICK), 0, 1), (drawn(second, CHICK), 8, 1)]))
            for first, second in ((up, down), (down, down), (down, up))]


MYNA = {'k': '#1a1620', 'b': '#6a4636', 'r': '#96684a', 'w': '#efe8d8', 'Y': '#f0bc30', 'o': '#e08c28'}
MYNAS = (
    ('.......kkk..', '......kkYYo.', '......kkkk..', '....bbbkk...', '...bbbbbb...', '..brrbbb....', '.kbwwbb.....', 'kk..bb......',
     '....o.o.....'),
    ('............', '............', '....bbb.....', '...bbbbbk...', '..brrbbbkk..', '.kbwwbbkkYo.', 'kk..bb..kkoo', '....o.o.....',
     '....o.o.....'),
    ('......kkk...', '....oYYkk...', '.....kkkk...', '....bbbkk...', '...bbbbbb...', '..brrbbb....', '.kbwwbb.....', 'kk..bb......',
     '....o.o.....'),
)


def mynas():
    return [finished(lined(drawn(rows, MYNA), (24, 20, 26, 255))) for rows in MYNAS]


# a wing beat from the side: how far the wing's tip stands over the back, down to under the belly and up again
BEAT = (7, 5, 2, -2, -5, -3, 1, 5)


def myna_flight():
    """Eight frames of a wing beat, the body stretched, the white patch in the wing seen as it goes down."""
    frames = []
    for i, tip in enumerate(BEAT):
        frame = blank(17, 17)
        pen = ImageDraw.Draw(frame)
        y = 8 + (0, 0, 1, 1, 0, 0, -1, -1)[i]
        pen.line([(2, y + 1), (11, y)], fill=hexed('#6a4636'), width=3)
        pen.line([(0, y + 1), (3, y + 1)], fill=hexed('#1a1620'), width=2)
        pen.rectangle([11, y - 1, 13, y + 1], fill=hexed('#1a1620'))
        pen.point((13, y - 1), fill=hexed('#f0bc30'))
        pen.point((14, y), fill=hexed('#e08c28'))
        pen.polygon([(9, y), (5, y), (3, y - tip), (6, y - tip)], fill=hexed('#33262a'))
        pen.line([(5, y - tip // 2), (8, y - tip // 2)], fill=hexed('#efe8d8'))
        frames.append(finished(frame))

    return frames


KITE = {'r': '#c8452c', 'R': '#ec7a48', 'y': '#e8b048', 'Y': '#fbe08c', 'k': '#4a2c28', 'w': '#f6ecd0'}
# the great Khmer kite: a bow over it, two leaf wings, a smaller tail wing
KITE_ROWS = ('.......kkkkkkk.......', '......k...k...k......', '.....k...kYk...k.....', '.rrr.....kyk.....rrr.', 'rRRRrrrrrkYkrrrrrRRRr',
             'rRRRRRRRRkykRRRRRRRRr', '.rrRRwwRRkYkRRwwRRrr.', '...rrrRRRkykRRRrrr...', '......rrrkYkrrr......', '.........kyk.........',
             '....yy...kYk...yy....', '....yYYyyykyyyYYy....', '.....yyYYYkYYYyy.....', '.......yyyyyyy.......')


def kite():
    """Eight frames of it leaning on the wind over a long line, two streamers behind."""
    whole = sized(drawn(KITE_ROWS, KITE), width=19)
    frames = []
    for i in range(8):
        turn = i / 8 * 2 * np.pi
        x, y = 34 + round(3 * np.sin(turn)), 4 + round(2 * np.sin(turn * 2))
        frame = blank(60, 74)
        pen = ImageDraw.Draw(frame)
        pen.line([(x + 9, y + 6), (x - 2, y + 34), (14, y + 58), (2, 73)], fill=hexed('#a89878'))
        for side, ink in ((3, '#c8452c'), (13, '#e8b048')):
            points = [(x + side + round(1.6 * np.sin(turn + down / 4)), y + 11 + down) for down in range(0, 22, 3)]
            pen.line(points, fill=hexed(ink))

        frame.alpha_composite(whole, (x, y))
        frames.append(finished(frame))

    return frames


OX = {'w': '#b89c7c', 's': '#8c7460', 'd': '#5c4c46', 'k': '#3c3438'}
OXEN = ('...........k.k.', '....ss.....sww.', '..sswwwsssswwd.', '.swwwwwwwwwwsd.', '.swwwwwwwwww...', 'd.swwwwwwws....', 'd.ssdssssds....')
STEPS = (('..d.d....d.d...', '..d..d...d..d..'), ('..d.d.....dd...', '..dd......dd...'))


def far_cart():
    """Four frames of an ox and its hooded cart, going home a long way off."""
    frames = []
    for i in range(4):
        frame = blank(40, 17)
        pen = ImageDraw.Draw(frame)
        frame.alpha_composite(drawn((*OXEN, *STEPS[i % 2]), OX), (25, 8))
        pen.line([(15, 10), (34, 10)], fill=hexed('#5c463a'))
        pen.rectangle([2, 9, 17, 10], fill=hexed('#6a4a38'))
        pen.rectangle([3, 3, 16, 8], fill=hexed('#b4905a'))
        pen.line([(4, 2), (15, 2)], fill=hexed('#e4cc94'))
        pen.line([(3, 3), (3, 8)], fill=hexed('#d8b878'))
        pen.rectangle([12, 5, 16, 8], fill=hexed('#5c463a'))
        pen.ellipse([5, 8, 13, 16], outline=hexed('#4c3a34'))
        pen.line(((9, 9, 9, 15), (6, 10, 12, 14), (6, 12, 12, 12), (6, 14, 12, 10))[i], fill=hexed('#8a6a50'))
        frames.append(finished(frame))

    return frames


def oxen():
    """The cart's team, unhitched, up to the knee in the lake a little way off: smaller and paler than on the road."""
    dress = [Image.open(DRESS / f'br-oxen-ford-{i}.png').convert('RGBA') for i in range(4)]

    return [finished(toward(sized(frame, height=29), (220, 214, 188), 0.16)) for frame in dress]


def pieces():
    return {'bz-hen': hens(HEN), 'bz-hen-grey': hens(GREY), 'bz-hen-cream': [mirrored(hen) for hen in hens(CREAM)], 'bz-chicks': chicks(),
            'bz-myna': mynas(), 'bz-myna-flight': myna_flight(), 'bz-kite': kite(), 'bz-far-cart': far_cart(), 'bz-oxen': oxen()}
