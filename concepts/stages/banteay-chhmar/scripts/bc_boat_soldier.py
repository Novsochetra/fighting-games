"""The second stone boat, which brings the wall's soldiers: shorter, darker and mossed, the lion-headed
serpent of the other painting at her prow, and along her side three niches, empty while the soldiers
are out and a carved rower again as each comes home. `SOLDIERS` says where the niches are.
"""
import numpy as np
from PIL import Image

from bc_boat_tools import Canvas, MOSS, STONE, painted, save_boat, speckle, stone_of

SOLDIERS = {'left': 33, 'deck': 96, 'top': 47, 'width': 165, 'height': 96,
            'niches': [8, 37, 66], 'niche': (22, 15), 'row': 3}
# a stone soldier's bust: h helmet, f face, b shoulders, s his round shield, x its boss, o shade
BUST = [
    '.....x......',
    '....hhs.....',
    '...hhhhs....',
    '..ooooooo...',
    '...ffffo....',
    '...ofofo....',
    '....fffo....',
    '..bbsoo.ss..',
    '.bbbbsbsllo.',
    '.bbbbsslxxlo',
    '.bobbsslxxlo',
    '.bb.bbosllo.',
    '..b.bbb.oo..',
]


def bust_colours():
    return {'h': STONE[7], 'f': STONE[8], 'o': STONE[2], 'b': STONE[6], 's': STONE[5], 'l': STONE[7],
            'x': STONE[9]}


def niche(canvas, x, y):
    width, height = SOLDIERS['niche']
    canvas.rect(x, y, width, height, STONE[2])
    canvas.rect(x + 1, y + 1, width - 2, height - 2, STONE[1])
    canvas.rect(x, y, width, 1, STONE[0])
    canvas.rect(x, y + height - 1, width, 1, STONE[7])
    canvas.rect(x + width - 1, y + 1, 1, height - 1, STONE[6])
    # the shape he left in the stone
    silhouette = {letter: STONE[2] for letter in bust_colours()}
    canvas.rows(x + 5, y + 1, BUST, silhouette)


def side():
    canvas = Canvas(SOLDIERS['deck'], 21)
    canvas.rect(0, 0, SOLDIERS['deck'], 21, STONE[4])
    canvas.rect(0, 0, SOLDIERS['deck'], 1, STONE[9])
    canvas.rect(0, 1, SOLDIERS['deck'], 1, STONE[6])
    canvas.rect(0, 2, SOLDIERS['deck'], 1, STONE[2])
    canvas.rect(0, 18, SOLDIERS['deck'], 3, STONE[3])
    canvas.rect(0, 20, SOLDIERS['deck'], 1, STONE[1])
    for x in SOLDIERS['niches']:
        niche(canvas, x, SOLDIERS['row'])
    for x in (2, 32, 61, 91):
        canvas.rect(x, 3, 3, 15, STONE[5])
        canvas.rect(x, 3, 1, 15, STONE[7])
        canvas.rect(x - 1, 9, 5, 2, STONE[7])

    return canvas.image()


def keel(canvas):
    """A high-sided hull down into the water: three more strakes, each shorter, under the niches."""
    left, top, deck = SOLDIERS['left'], SOLDIERS['top'], SOLDIERS['deck']
    for index, (inset, high) in enumerate([(-14, 7), (-12, 7), (-8, 7), (-2, 7), (6, 6)]):
        row = top + 21 + sum((7, 7, 7, 7, 6)[:index])
        canvas.rect(left + inset, row, deck - inset * 2, high, STONE[max(1, 3 - index // 2)])
        canvas.rect(left + inset, row, deck - inset * 2, 1, STONE[max(2, 6 - index)])
        canvas.rect(left + inset, row + high - 1, deck - inset * 2, 1, STONE[1])
        for joint in range(left + inset + 7 + index * 5, left + deck - inset - 4, 19):
            canvas.rect(joint, row + 1, 1, high - 2, STONE[1])
    for x in range(left + 2, left + deck - 8, 12):
        canvas.rows(x, top + 22, ['jjjjjj', '.jiij.', '..ii..'], {'j': STONE[6], 'i': STONE[5]})
    speckle(canvas, left + 4, top + 30, 34, 12, MOSS[:2], 34, 0.3)
    speckle(canvas, left + 62, top + 34, 30, 10, MOSS[:2], 35, 0.3)


def body():
    source = painted('warboat')
    canvas = Canvas(SOLDIERS['width'], SOLDIERS['height'])
    left, top, deck = SOLDIERS['left'], SOLDIERS['top'], SOLDIERS['deck']
    rail = stone_of(source.crop((58, 38, 58 + deck, 47)), rust_keeps=False, shift=-2)
    canvas.paste(rail, left, top - 9)
    keel(canvas)
    canvas.paste(stone_of(source.crop((0, 0, 35, 67)), shift=-1), 0, top - 47)
    canvas.paste(side(), left, top)
    neck = np.asarray(source.crop((199, 0, 235, 67))).copy()
    neck[:44, :8] = 0
    canvas.paste(stone_of(Image.fromarray(neck), shift=-1), left + deck - 2, top - 47)
    speckle(canvas, left, top + 12, 40, 9, MOSS[:2], 31, 0.3)
    speckle(canvas, left + 58, top - 9, 34, 12, MOSS, 32, 0.28)
    speckle(canvas, 4, top - 24, 16, 18, MOSS[:2], 33, 0.3)
    canvas.outline(STONE[0])

    return canvas.image()


def bust():
    canvas = Canvas(14, 15)
    canvas.rows(1, 1, BUST, bust_colours())
    canvas.outline(STONE[0])

    return canvas.image()


def paint_soldier_boat():
    return save_boat(body(), 'bc-soldierboat.png'), save_boat(bust(), 'bc-soldierboat-bust.png')
