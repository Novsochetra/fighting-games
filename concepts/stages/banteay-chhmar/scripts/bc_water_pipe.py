"""The baray's one running water: a thread from a split bamboo pipe out of the bank, caught in a
glazed jar that has long been full, so it spills down its flank into a small dark pool.

    fx/bc-pipe-0..5   34 x 30   the last row is the ground; the pipe enters at the right edge

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python bc_water_pipe.py
"""
import numpy as np
from PIL import Image

from bc_life_tools import blank, dot, keep, rows

FRAMES = 6
BAMBOO = {'O': (52, 40, 26), 'l': (232, 206, 120), 'm': (188, 152, 72), 'd': (126, 96, 48)}
JAR = ['...OOOOOOOO...', '..OllmmmmddO..', '...OOOOOOOO...', '..OlmmmmmmdO..', '.OllmmmmmmddO.', 'OllmmmmmmmmddO',
       'OlmmmmmmmmmddO', 'OlmmmmmmmmmddO', '.OmmmmmmmmddO.', '..OmmmmmmddO..', '...OOOOOOOO...']
GLAZE = {'O': (38, 26, 22), 'l': (176, 116, 70), 'm': (128, 74, 48), 'd': (84, 46, 36)}
WHITE, PALE, MID = (240, 250, 232), (176, 216, 200), (104, 166, 154)


def pipe(canvas):
    """The bamboo comes down to the left from the bank, on a forked stick."""
    for step in range(19):
        x, y = 33 - step, 6 + step * 4 // 18
        for dy, key in enumerate('OlmdO'):
            dot(canvas, x, y + dy - 1, BAMBOO['l' if step % 7 == 6 and key != 'O' else key])

    dot(canvas, 14, 10, BAMBOO['O'])
    dot(canvas, 14, 11, (60, 46, 30))
    for row in range(14, 30):
        dot(canvas, 26, row, BAMBOO['d'])
        dot(canvas, 27, row, BAMBOO['O'])

    for x, y in ((25, 13), (24, 12), (28, 13), (29, 12)):
        dot(canvas, x, y, BAMBOO['m'])


def water(canvas, frame):
    for row in range(11, 20):
        beat = (row + 7 - frame * 2) % 6
        x = 14 - (row > 15)
        dot(canvas, x, row, WHITE if beat < 2 else PALE)
        if beat == 3 and row > 14:
            dot(canvas, x - 1, row, MID)

    for x, up in ((12, 1 + frame % 2), (16, 1 + (frame + 1) % 2), (11 + frame % 3, 2), (17 - frame % 3, 3)):
        if (x + frame) % 3:
            dot(canvas, x, 20 - up, WHITE)

    for row in range(21, 29):
        if (row - frame) % 4 < 2:
            dot(canvas, 9 + (row > 25), row, PALE)

    reach = 6 + frame % 3 * 2
    for x in range(8 - reach // 2, 9 + reach):
        dot(canvas, x, 29, PALE if (x + frame) % 4 else MID)
    dot(canvas, 9 - reach // 2 - 2, 29, (*MID, 150))


def picture(frame):
    canvas = blank(34, 30)
    pipe(canvas)
    out = Image.fromarray(canvas)
    out.alpha_composite(rows(JAR, GLAZE), (8, 19))
    canvas = np.asarray(out).copy()
    water(canvas, frame)
    for x in range(11, 18):
        dot(canvas, x, 20, PALE if (x + frame) % 3 else WHITE)

    return Image.fromarray(canvas)


if __name__ == '__main__':
    keep({f'bc-pipe-{frame}': picture(frame) for frame in range(FRAMES)})
