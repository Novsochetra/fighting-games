"""The bones of the causeway: the paving's lip, the long blocks it lies on, columns with their heads, brackets
that step out from them, and the solid piers. Every part takes offsets from the zone's wall and rows of the
screen."""
import numpy as np

from bm_scene_causeway_block import lay, lengths, stone

WATER = 197
ODD = 0.2


def ink_of(sheet, share=ODD):
    return 'odd_stone' if sheet.random.random() < share else 'stone'


def lip(sheet, left, right, row, sizes=(15, 38)):
    """The paving from the side: slabs with the sun on their top row, a worn face, and a dark bed."""
    random = sheet.random
    for wide in lengths(right - left, sizes, random):
        tall = int(random.choice((6, 7, 7, 8)))
        slab(sheet, (left, row, wide, tall), ink_of(sheet, 0.3))
        left += wide


def slab(sheet, box, ink):
    left, row, wide, tall = box
    random = sheet.random
    stone(sheet, (left, row, wide, tall), 4.1, ink, chips=0)

    top = np.full((2, wide - 1), np.nan)
    top[0] = 6
    glint = sheet.patch[row % sheet.patch.shape[0], left:left + wide - 1]
    top[0, :len(glint)] += np.where(glint > 0.1, 1, 0)
    top[1] = 5
    top[1, 1:][random.random(wide - 2) < 0.12] = 4
    lay(sheet, top, (left, row), ink)

    # a roll of light along its lower edge, broken where it is worn, and the dark it throws
    roll = np.where(sheet.grit[(row + 5) % 80, left:left + wide - 1] > -0.25, 4.9, 3)[None]
    lay(sheet, roll, (left, row + tall - 3), ink)
    lay(sheet, np.full((1, wide - 1), 1.6), (left, row + tall - 2), ink)

    if wide > 13 and random.random() < 0.5:
        deep, turned = int(random.integers(2, 5)), random.random() < 0.6
        for i in range(deep):
            at = left + wide - 2 - i if turned else left + i
            lay(sheet, np.full((deep - i, 1), 0.4), (at, row + tall - 1 - deep + i), ink)


def beams(sheet, left, right, row, foot, sizes=(14, 31)):
    """The long blocks in the slabs' shade, no two with their feet level. Gives back where each one ends."""
    random = sheet.random
    feet = []
    for wide in lengths(right - left, sizes, random):
        deep = foot + int(random.choice((-2, -1, 0, 1, 2, 3)))
        stone(sheet, (left, row, wide, deep - row), 2.1, ink_of(sheet, 0.04), chips=2, lit=0.75)
        lay(sheet, np.full((1, wide - 1), 1.0), (left, row), 'stone')
        feet.append((left, left + wide, deep))
        left += wide

    return feet


def turned(wide):
    """The light round a shaft in planes with one step between them."""
    across = np.linspace(0, 1, wide)

    return np.select([across < 0.12, across < 0.36, across < 0.68, across < 0.88], [4.4, 5, 3.6, 2.6], 1.6)


def shaft(sheet, middle, top, foot, wide=15, split=None):
    """A column of drums from `top` down to `foot`."""
    random = sheet.random
    left = middle - wide // 2
    rough = np.where(sheet.grit > 0.5, 0.8, np.where(sheet.grit < -0.55, -0.8, 0))
    last = 0
    while top < foot:
        tall = int(random.choice([one for one in (6, 8, 9, 11, 13) if abs(one - last) > 1]))
        tall = min(tall, foot - top)
        face = np.repeat(turned(wide)[None], tall, 0) + rough[top % 80:top % 80 + 1, left:left + wide] * 0.6
        face = face + rough[(top + np.arange(tall)) % rough.shape[0]][:, left:left + wide] * 0.6
        face[0] += 0.7
        face[-1] = np.where(np.linspace(0, 1, wide) < 0.4, 2.2, 0.6)
        if split and split < tall:
            face[2:, wide // 2 + 1] = 0.6

        lay(sheet, face, (left, top), ink_of(sheet, 0.18))
        top, last = top + tall, tall


def head(sheet, middle, row, wide=21):
    """A column's head: a wide bed, a shadow, a narrower neck, lit from the left."""
    for y, (shrink, tone) in enumerate(((0, 4.2), (0, 3.2), (0, 2.2), (2, 0.6), (1, 3.8), (2, 2.4))):
        size = wide - shrink * 2
        across = np.linspace(0, 1, size)
        face = tone + np.where(across < 0.25, 1.0, np.where(across > 0.8, -1.2, 0))
        lay(sheet, face[None], (middle - size // 2, row + y), 'stone')

    return row + 6


def bracket(sheet, side, row, hand, steps=((15, 8), (9, 7))):
    """Two stones stepping out from a column's `side`, the lower one shorter; `hand` is 1 to the right."""
    for wide, tall in steps:
        left = side if hand > 0 else side - wide
        stone(sheet, (left, row, wide + 1, tall), 2.0, 'stone', chips=3, lit=0.8)
        row += tall - 1


def column(sheet, middle, row, foot=WATER, brackets=(1, -1), wide=15, steps=((15, 8), (9, 7))):
    """A whole column under the road's `row`, with the stones that step out from it on the sides named."""
    for hand in brackets:
        bracket(sheet, middle + hand * (wide // 2 + 1), row, hand, steps)

    shaft(sheet, middle, head(sheet, middle, row, wide + 6), foot, wide)


def pier(sheet, left, right, top, foot=WATER + 4, tones=(3.7, 2.7), ragged=3, talls=(9, 13)):
    """Solid masonry: courses of great blocks, lighter toward the sun's side, its two sides not quite plumb."""
    random = sheet.random
    row = top
    while row < foot:
        tall = min(int(random.integers(*talls)), max(5, foot - row))
        start = left - int(random.integers(0, ragged))
        end = right + int(random.integers(0, ragged))
        for wide in lengths(end - start, (12, 25), random):
            share = np.clip((start - left) / max(1, right - left), 0, 1)
            tone = tones[0] + (tones[1] - tones[0]) * share
            stone(sheet, (start, row, wide, tall), tone, ink_of(sheet), chips=2, lit=0.8)
            start += wide

        row += tall
