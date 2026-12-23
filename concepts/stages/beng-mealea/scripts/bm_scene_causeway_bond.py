"""Masonry laid by hand: stones by their places, so no joint stands over another and every one that was
moved, set back or broken was meant to be; and the roots that come down over it."""
import numpy as np

from bm_scene_causeway_block import INK, lay, stone


def laid(sheet, row, tall, stones, tone, lit=0.8):
    """One course. `stones` are (left, wide) or (left, wide, {what is its own}): `tone` more or less than the
    course's, `down` and `tall` more than it, its `ink`, how `chipped` its corners are."""
    for left, wide, *own in stones:
        look = dict(tone=0, down=0, tall=0, ink='stone', chipped=2, **{}) | (own[0] if own else {})
        box = (left, row + look['down'], wide, tall + look['tall'])
        stone(sheet, box, tone + look['tone'], look['ink'], chips=look['chipped'], lit=lit)


def gone(sheet, box):
    """A hole right through: the lake on the other side is seen in it, its jambs lit on the right."""
    left, top, right, foot = box
    sheet.tone[top:foot, left:right] = np.nan


def corbelled(sheet, middle, rows, widest, step=4):
    """An opening whose stones step out toward its top, from `rows` (top, foot); as it widens downward its
    left jamb lies in shade and its right one takes the light off the water."""
    top, foot = rows
    for row in range(top, foot):
        half = min(widest, 2 + ((row - top) // step) * 3)
        gone(sheet, (middle - half, row, middle + half + 1, row + 1))
        sheet.tone[row, middle - half - 1] = 0.6
        sheet.tone[row, middle + half + 1] = 3.8 if (row - top) % step else 0.8


def rooted(sheet, points, thick=3):
    """A root through `points` (x, y), thinner as it goes, round in the light: pale on its left, dark on its
    right, its shade on the stones beside it."""
    ends = [(start, end) for start, end in zip(points, points[1:])]
    total, gone_by = sum(max(1, end[1] - start[1]) for start, end in ends), 0
    for start, end in ends:
        for y in range(start[1], end[1]):
            share = (y - start[1]) / max(1, end[1] - start[1])
            x = round(start[0] + (end[0] - start[0]) * (share * share * (3 - 2 * share)))
            wide = max(1, round(thick * (1 - 0.65 * gone_by / total)))
            if not np.isnan(sheet.tone[y, min(sheet.tone.shape[1] - 1, x + wide)]):
                sheet.tone[y, x + wide] = max(0.4, sheet.tone[y, x + wide] - 1.6)

            tones = np.linspace(4.6, 2, wide) if wide > 1 else np.array([3.6])
            lay(sheet, tones[None] - (0.7 if y % 7 == 3 else 0), (x, y), 'root')
            gone_by += 1
