"""The monitor that suns itself on the Ravine's boulder step (`dress/ra-monitor-0..3.png`): one pale line down its
back, a few spots under it, its head up in the light; it looks out, looks up, and tastes the air twice.
"""
import numpy as np

from sp_layers_west_kit import image

WIDE, TALL = 38, 17
LINE, HEAD_LIT, EYE, TONGUE = (238, 212, 148), (250, 228, 172), (26, 34, 44), (176, 74, 52)
UNDER_LINE, SPOT, DEEP = (92, 66, 52), (222, 182, 108), (30, 46, 56)
# its flank from the sun down to the belly's shade, and the far legs
FLANK = [(180, 134, 82), (150, 108, 68), (112, 82, 60), (66, 74, 74)]
FAR = (58, 60, 62)
# (column, middle row, half how thick) from the tail's tip to the snout
SPINE = [(0, 15.5, 0.5), (3, 15, 0.6), (7, 13, 1.0), (11, 11.6, 1.5), (15, 10.6, 2.3), (19, 10, 2.9), (23, 9.4, 2.9), (26, 8, 2.4), (28, 6, 1.9), (30, 4.4, 1.7)]
SPOTS = [(13, 11), (16, 11), (19, 11), (22, 10)]
RINGS = [(4, 1), (7, 1), (10, 1)]
# (column, row) of each leg from where it leaves the body to its toes
NEAR = [[(16, 12), (15, 13), (14, 14), (15, 15), (16, 15), (17, 15)], [(24, 11), (25, 12), (26, 13), (26, 14), (27, 15), (28, 15)]]
BACK = [[(19, 13), (20, 14), (21, 15), (22, 15)], [(28, 10), (29, 11), (30, 12), (31, 13), (32, 13)]]
# its head by rows, from the brow down: l the light on it, f flank, d its jaw's shade, o its eye
HEAD = ['.lll...', 'llolll.', 'fflllll', '.fffff.', '..ddd..']
# how far up the head is in each frame, and whether its tongue is out
LOOKS = [(0, False), (1, False), (0, True), (1, True)]


def body(values, up):
    columns, middles, halves = (np.array(one) for one in zip(*SPINE))
    for x in range(SPINE[-1][0] + 1):
        rise = up * np.clip((x - 25) / 4, 0, 1)
        middle, half = np.interp(x, columns, middles) - rise, np.interp(x, columns, halves)
        first, last = round(middle - half), round(middle + half)
        for y in range(first, last + 1):
            share = (y - first) / max(1, last - first)
            values[y, x] = (*FLANK[min(3, int(share * 3.6))], 255)

        if last - first > 2:
            values[first + 1, x] = (*UNDER_LINE, 255)

        values[first, x] = (*LINE, 255)
        if values[min(TALL - 1, last + 1), x, 3] == 0:
            values[min(TALL - 1, last + 1), x] = (*DEEP, 255)


def legs(values, lines, tone):
    for line in lines:
        for i, (x, y) in enumerate(line):
            values[y, x] = (*tone, 255)
            if i < len(line) - 2:
                values[y, x + 1] = (*(FLANK[2] if tone != FAR else FAR), 255)

            if y + 1 < TALL and values[y + 1, x, 3] == 0:
                values[y + 1, x] = (*DEEP, 255)


def head(values, up, tongue):
    tones = {'l': HEAD_LIT, 'f': FLANK[0], 'd': FLANK[2], 'o': EYE}
    for y, row in enumerate(HEAD):
        for x, one in enumerate(row):
            if one != '.':
                values[2 - up + y, 29 + x] = (*tones[one], 255)

    if tongue:
        for x, y in ((36, 5), (37, 6)):
            values[y - up, x] = (*TONGUE, 255)


def monitor(look):
    up, tongue = LOOKS[look]
    values = np.zeros((TALL, WIDE, 4), float)
    legs(values, BACK, FAR)
    body(values, up)
    legs(values, NEAR, FLANK[1])
    for x, y in SPOTS:
        values[y, x:x + 2] = (*SPOT, 255)

    for x, wide in RINGS:
        column = values[:, x:x + wide]
        column[column[..., 3] > 0, :3] = UNDER_LINE

    head(values, up, tongue)

    return image(values)


def build():
    return {f'ra-monitor-{i}': monitor(i) for i in range(len(LOOKS))}
