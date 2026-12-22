"""The carved brick by the lantern and in the seep: one rosette of eight petals round a dot. The painted
one it takes the place of had two bright leaves over a long one, and at play size that was a face.
`sp_dress.py` puts it in and stands it on its shadow.
"""
from PIL import Image

from sp_zone_fig_draw import MORTAR, blank, dot

CLAY = [(182, 126, 84), (154, 102, 70), (128, 84, 62), (98, 68, 56), (76, 58, 54)]
MARKS = {'m': (158, 158, 88), 'n': (112, 118, 68), '-': MORTAR}

# every petal is one size with its own lit and shaded side, so no two of them pair up into eyes
BRICK = '''
.0000100000012....
011111111121123-..
01333333333333243-
013....011....243-
013.00.012.01.243-
013.011.1.012.243-
113..11.1.12..243-
01301..333..01243-
01311133033111243-
01312..333..12243-
113..01.1.01..243-
013.011.1.112.343-
013.11.011.12.243-
013....012....243-
01222222222222243-
022121222222m2243-
01223222322nm3mn3-
'''
FIELD = (3, 14, 3, 14)


def rosette():
    lines = BRICK.split()
    values = blank(len(lines[0]), len(lines))
    left, right, top, foot = FIELD
    for y, line in enumerate(lines):
        for x, mark in enumerate(line):
            if mark == '.' and left <= x < right and top <= y < foot:
                dot(values, x, y, CLAY[3 + (x == left or y == top)])
            elif mark != '.':
                dot(values, x, y, MARKS.get(mark) or CLAY[int(mark)])

    return Image.fromarray(values, 'RGBA')
