"""Lotus on the court's water, drawn pixel by pixel."""
from PIL import Image

from pd_hill_kit import canvas

LOTUS = {'w': '#fff4e2', 'p': '#f8d3c4', 'q': '#e59ca0', 'r': '#b4607a', 'y': '#f4cc6a',
         'l': '#d2cc7c', 'm': '#8a9a4a', 'n': '#5c7238', 'd': '#33452c', 's': '#4a5c32'}
FLOWER = '''
.......w.......
.....pwwwp.....
..w..pwwwq..p..
..wp.pwywq.pq..
...wwpywyqpqq..
.wwwwppqqpqqqq.
..pppppqqqqqr..
....rrrrrrr....
.......s.......
'''
PAD = '''
...llllllllmmm.....
.llmmmmmmmmmmmnnn..
lmmnnnnnnnnnnnnnddd
...ddddddddddddd...
'''
SMALL = '''
..llllmm...
lmmmmmnnnn.
..ddddddd..
'''
CURLED = '''
.lm.........
.lmm...llm..
..mmllmmmnn.
.lmmmmmnnnnd
...ddddddd..
'''


def drawn(art):
    rows = art.strip('\n').split('\n')
    out = Image.new('RGBA', (max(map(len, rows)), len(rows)))
    for y, row in enumerate(rows):
        for x, key in enumerate(row):
            if key in LOTUS:
                colour = LOTUS[key]
                out.putpixel((x, y), tuple(int(colour[i:i + 2], 16) for i in (1, 3, 5)) + (255,))

    return out


def cluster(width, height, *placed):
    out = canvas(width, height)
    for art, x, foot in placed:
        piece = drawn(art)
        out.alpha_composite(piece, (x, foot - piece.height))

    return out


def lotus():
    return {
        'court-lotus-a': cluster(30, 13, (PAD, 0, 13), (FLOWER, 8, 11), (SMALL, 19, 12)),
        'court-lotus-c': cluster(25, 6, (CURLED, 0, 6), (SMALL, 14, 6)),
        'court-lotus-d': cluster(17, 11, (SMALL, 3, 11), (FLOWER, 1, 9)),
    }
