"""The lotus nearest the screen in the Moat (`moat-front`, `moat-front-b`), drawn leaf by leaf: each pad a shallow
bowl seen from a little over it, a notch cut to its stem, ribs running out to its rim, the far rim curled up so its
pale underside shows, its left half in the sun and its right one in the water's teal. `sp_layers_west_moat.py` lays it.
"""
import numpy as np
from PIL import Image

from sp_mason import rgb

LEAF = ['#16323a', '#203f40', '#31503f', '#4b6040', '#6c7446', '#949052', '#c4b878']
UNDER = ['#4d6656', '#7a8a62', '#aaa874']
PETAL = ['#5a6a5c', '#8e8e70', '#bdb48c', '#e0d6ac']
WIDE, TALL = 76, 32


def put(out, x, y, tone):
    if 0 <= y < TALL and 0 <= x < WIDE:
        out[y, x] = (*rgb(tone), 255)


def rim_of(angle, uneven):
    """how far out the leaf reaches there: no pad is a true oval"""

    return 1 + 0.05 * np.sin(angle * 3 + uneven) + 0.035 * np.sin(angle * 7 + uneven * 2)


def pad(out, middle, reach, notch, uneven):
    (cx, cy), (rx, ry) = middle, reach
    for y in range(cy - ry - 2, cy + ry + 3):
        for x in range(cx - rx - 2, cx + rx + 3):
            across, down = (x - cx) / rx, (y - cy) / ry
            angle, out_to = np.arctan2(down, across), np.hypot(across, down)
            rim = rim_of(angle, uneven)
            if out_to > rim or (abs(np.angle(np.exp(1j * (angle - notch)))) < 0.17 and out_to > 0.12):
                continue

            put(out, x, y, LEAF[lit_at(angle, out_to / rim, across, down)])


def lit_at(angle, share, across, down):
    """the ribs dark with a lit side, the left plane in the sun, the rim caught by it"""
    plane = 4 if across + down * 0.5 < -0.28 else 3 if across + down * 0.4 < 0.3 else 2
    rib = (angle * 11 / (2 * np.pi)) % 1
    if share > 0.16 and rib < 0.13:
        return max(1, plane - 2)

    if share > 0.3 and 0.13 <= rib < 0.3 and across < 0.35:
        return min(5, plane + 1)

    if share > 0.86:
        return 6 if down < 0.1 and across < 0.45 else 1 if down > 0.45 else plane

    return plane - (down > 0.45)


def curl(out, middle, reach, span):
    """the rim turned up over its far right side: two rows of the pale underside, dark where it folds"""
    (cx, cy), (rx, ry) = middle, reach
    start, end = span
    for x in range(round(cx + rx * np.cos(start)), round(cx + rx * np.cos(end)) + 1):
        edge = round(cy - ry * np.sqrt(max(0, 1 - ((x - cx) / rx) ** 2)))
        rise = 1 + round(2 * np.sin(np.pi * (x - cx - rx * np.cos(start)) / (rx * (np.cos(end) - np.cos(start)) + 1)))
        for i in range(rise):
            put(out, x, edge - i, UNDER[2 if i == rise - 1 else 1])

        put(out, x, edge + 1, LEAF[1])


def bud(out, x, foot, top):
    for y in range(top + 6, foot):
        put(out, x + (y > foot - 5), y, LEAF[2])
        put(out, x + 1 + (y > foot - 5), y, LEAF[1])

    for dy, (left, right) in enumerate([(0, 1), (-1, 2), (-2, 3), (-3, 4), (-3, 4), (-3, 4), (-2, 3), (-1, 2)]):
        for dx in range(left, right + 1):
            step = 3 if dx <= left + 1 and dy < 5 else 0 if dx == right else 1 if dx > 1 else 2
            put(out, x + dx, top + dy, PETAL[step])

    for dx, dy in ((0, 2), (0, 3), (1, 4), (1, 5)):
        put(out, x + dx, top + dy, PETAL[1])


def near_lotus():
    """a wide pad, a smaller one lapping it and a flower not open yet, dark at their feet"""
    out = np.zeros((TALL, WIDE, 4))
    bud(out, 58, TALL, 0)
    pad(out, (60, 16), (13, 6), 2.4, 1.0)
    pad(out, (25, 12), (22, 8), -0.72, 0.4)
    curl(out, (25, 12), (22, 8), (-1.2, -0.12))

    return Image.fromarray(out.round().astype(np.uint8), 'RGBA')


if __name__ == '__main__':
    import sys
    one = near_lotus()
    back = Image.new('RGBA', one.size, (58, 106, 104, 255))
    back.alpha_composite(one)
    back.resize((one.width * 10, one.height * 10), 0).save(sys.argv[1])
