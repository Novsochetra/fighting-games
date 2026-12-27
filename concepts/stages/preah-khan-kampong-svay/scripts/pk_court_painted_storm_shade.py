"""Krut in his storm before he comes out of it (`fx/krut-shade-0` to `-4`): four frames of his own sheet, every pixel of each, laid by its
lightness in one of four dark tones of the storm. Nothing is drawn on him and nothing goes before him; `-4`, the first of him, is a
tone nearer the storm. His eye keeps its own pixels, and `fx/krut-glint-<frame>-0` and `-1`, laid over it, are the gold of his beak
and then of his crown as they stand in the same frame.

    ~/flux3-env/bin/python pk_court_painted_storm_shade.py
"""
import numpy as np
from PIL import Image

from pk_fx_lib import GAME, picture, save
from pk_wall_painted_cut import LUMA

SHEET = GAME / 'assets/sprites/enemies/krut.png'
FRAME = (364, 296)
# his wings spread, thrown up, high, and tipping over into his swoop: the row and the column of the sheet, and his eye in it
POSES = ((0, 1, (179, 145)), (5, 1, (170, 142)), (0, 0, (179, 144)), (7, 0, (194, 157)))
# two pixels to one of the storm's, and his eye in the middle: `render/scene/ambient/storm-eyes.js` has half of both sizes
SIZE, GLINT = 300, 48
TONES = np.array(((31, 19, 18), (44, 27, 24), (60, 36, 31), (78, 47, 39)))
FAINT = np.array(((48, 30, 26), (58, 35, 31), (68, 41, 36), (80, 48, 41)))
# as light as his lines, the shade of his feathers, his feathers, and all that is gold
STEPS = (26, 62, 104)
# his eye, his beak and his crown round the middle of the picture: columns and rows, and how much green his gold has
EYE, BEAK, CROWN = (-3, 3, -2, 3), (4, 17, -2, 9), (-14, 11, -34, -4)
GOLD = 128


def framed(row, column, eye, size):
    sheet = Image.open(SHEET).convert('RGBA')
    left, top = column * FRAME[0] + eye[0] - size // 2, row * FRAME[1] + eye[1] - size // 2
    cell = Image.new('RGBA', sheet.size)
    box = (column * FRAME[0], row * FRAME[1], (column + 1) * FRAME[0], (row + 1) * FRAME[1])
    cell.paste(sheet.crop(box), box[:2])

    return np.array(cell.crop((left, top, left + size, top + size)))


def within(shape, *boxes):
    rows, columns = np.mgrid[:shape[0], :shape[1]] - shape[0] // 2

    return np.any([(columns >= left) & (columns < right) & (rows >= top) & (rows < bottom)
                   for left, right, top, bottom in boxes], axis=0)


def gold_of(art, *boxes):
    return (art[..., 3] > 0) & (art[..., 1] > GOLD) & within(art.shape[:2], *boxes)


def shade(art, tones):
    laid = tones[np.digitize(art[..., :3] @ LUMA, STEPS)]

    return picture(np.where(gold_of(art, EYE)[..., None], art[..., :3], laid), (art[..., 3] > 0) * 255)


if __name__ == '__main__':
    for number, pose in enumerate(POSES):
        save(shade(framed(*pose, SIZE), TONES), f'krut-shade-{number}')
        head = framed(*pose, 2 * GLINT)
        for more, boxes in enumerate(((EYE, BEAK), (EYE, BEAK, CROWN))):
            save(picture(head[..., :3], gold_of(head, *boxes) * 255), f'krut-glint-{number}-{more}')
    save(shade(framed(*POSES[0], SIZE), FAINT), 'krut-shade-4')
