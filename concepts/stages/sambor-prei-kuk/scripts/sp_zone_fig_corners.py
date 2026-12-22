"""The two corner stones of the Fig Ruin's near tower (`fig-near.png`): the painting put a carved thing on each
that reads as a seated statue, and no carving here shows a figure. What is left of a corner is bare brick,
fallen back in low steps, moss and a fern on them. Used by `sp_layers_east_fig.py` on the painting's own pixels.
"""
import numpy as np
from PIL import Image

from sp_dress_kit import dice

# the tower's own bricks: lit edge, lit top, their bodies, and the joints between
SUNNY = dict(edge=(250, 214, 158), top=(229, 124, 72), body=[(207, 100, 63), (190, 82, 52), (168, 66, 46)], joint=(67, 26, 33))
SHADED = dict(edge=(66, 26, 34), top=(112, 42, 42), body=[(102, 35, 37), (87, 28, 36), (74, 28, 36)], joint=(18, 26, 32))
MOSS = [(190, 186, 72), (130, 142, 60), (84, 104, 62)]
SHADED_MOSS = [(98, 106, 52), (70, 84, 50), (48, 66, 58)]
# the carved thing's box and the row the corner stands on, then each course from the lowest up: where it begins
# and where it ends against the tower, in the painting's columns
LEFT = dict(box=(11, 81, 31, 110), wall=26, notch=(31, 94, 34, 99), courses=[(12, 31), (14, 31), (17, 34), (20, 34)], out=-1, tones=SUNNY, moss=MOSS)
RIGHT = dict(box=(101, 81, 118, 110), wall=102, notch=(97, 94, 101, 110), courses=[(97, 117), (97, 115), (97, 111), (97, 108)], out=1, tones=SHADED, moss=SHADED_MOSS)
FOOT, COURSE = 110, 4


def cleared(values, side):
    """the carved thing gone, and the ledge behind it ended in brick, not in the thing's own outline"""
    left, top, right, foot = side['box']
    part = values[top:foot, left:right]
    red, green, blue = (part[..., i].astype(int) for i in range(3))
    brick = (red > green * 1.5) & (red > blue * 1.4)

    rows, columns = np.mgrid[top:foot, left:right]
    inner, ledge = (columns >= side['wall'], columns >= 22) if side['out'] < 0 else (columns <= side['wall'], columns <= 105)
    kept = (inner & (rows < 89)) | (brick & ledge & (rows >= 88) & (rows < 94))
    part[~kept] = 0

    left, top, right, foot = side['notch']
    values[top:foot, left:right] = 0


def laid(values, y, span, side, rng):
    """one course: three rows of brick on a joint, its outer end chipped, the top of the step it leaves in the light"""
    left, right = span
    tones, out = side['tones'], side['out']
    x = left - int(rng.integers(0, 4))
    while x < right:
        long, body = int(rng.integers(6, 10)), int(rng.integers(3))
        for column in range(max(left, x), min(right, x + long)):
            top = tones['top'] if rng.random() < 0.6 else tones['body'][0]
            low = tones['body'][min(2, body + int(rng.random() < 0.3))]
            for row, tone in enumerate((top, tones['body'][body], low, tones['joint'])):
                values[y + row, column] = (*tone, 255)

            if column == x + long - 1 and column < right - 1:
                values[y:y + 3, column] = (*tones['joint'], 255)

        x += long

    end = left if out < 0 else right - 1
    values[y:y + 2, end] = (*tones['edge'], 255)
    values[y + 3, end] = 0


def grown(values, side, rng):
    """moss lies on what each step leaves bare, thick at one end and gone at the other"""
    courses = side['courses']
    for at, (low, high) in enumerate(zip(courses, courses[1:])):
        y = FOOT - 1 - at * COURSE - 3
        left, right = (low[0], high[0]) if side['out'] < 0 else (high[1], low[1])
        for x in range(left, right + 1):
            if rng.random() < 0.7 and values[y, min(x, values.shape[1] - 1), 3]:
                values[y, x, :3] = side['moss'][0]
                values[y + 1, x, :3] = side['moss'][1 + int(rng.integers(2))] if rng.random() < 0.6 else values[y + 1, x, :3]


def corners(ruin):
    values = np.asarray(ruin.convert('RGBA')).copy()
    for name, side in (('left', LEFT), ('right', RIGHT)):
        rng = dice(f'fig-corner-{name}')
        cleared(values, side)
        for at, span in enumerate(side['courses']):
            laid(values, FOOT - (at + 1) * COURSE, span, side, rng)

        grown(values, side, rng)

    return Image.fromarray(values, 'RGBA')
