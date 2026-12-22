"""The village's buffalo and her calf on their way out of the quarry: what shows over the flood of a beast
swimming to the right, seen from its side. Head, both horns and the hump of the back stand apart, water
between them, or the whole is a grey smear at the size it is seen at. Four beats: the ear turns, the
water's line slides. The wake is the game's own."""
import numpy as np

from pd_hill_kit import picture_of

FRAMES = 4
HIDE = [(28, 24, 30), (52, 46, 54), (80, 72, 80), (112, 104, 110), (150, 144, 148), (206, 212, 210)]
HORN = [(92, 72, 52), (168, 142, 100), (226, 208, 166), (246, 236, 206)]
MUZZLE = (142, 104, 104)
RING = (206, 206, 190)

# the head, `.` clear, 0-5 the hide, dark to wet; m the muzzle, e the eye, n the nostril
HEAD = ['....4554......',
        '...3444543....',
        '..23343e443...',
        '..1233333443..',
        '..11223333mm4.',
        '...1122233mnm.',
        '....111222mm1.']
# the two horns, `(column, row, tone)` each: back and up from the poll, their tips turned in
NEAR_HORN = [(6, 7, 1), (5, 7, 2), (4, 7, 2), (3, 6, 2), (2, 6, 1), (2, 5, 2), (1, 5, 2), (1, 4, 3), (1, 3, 3), (2, 2, 3), (2, 1, 2), (3, 0, 3),
             (5, 8, 0), (4, 8, 0), (3, 7, 0), (6, 8, 1), (2, 4, 1), (2, 3, 1), (3, 1, 1)]
FAR_HORN = [(9, 7, 1), (10, 6, 1), (11, 5, 2), (12, 4, 2), (12, 3, 2), (12, 2, 1), (11, 1, 2), (10, 7, 0), (11, 6, 0), (12, 5, 0), (13, 3, 0), (13, 4, 0)]


def hump(pixels, left, wide, tall, line, seed):
    """The back: a low mound, wet along its top in broken runs, its ribs in shade toward the water."""
    rng = np.random.default_rng(seed)
    for x in range(wide):
        share = (x + 0.5) / wide
        high = tall * np.sin(np.pi * share ** 0.8) ** 0.7
        for up in range(round(high)):
            from_top = round(high) - 1 - up
            tone = 5 if from_top == 0 and (x + seed) // 3 % 4 != 3 else 4 if from_top <= 1 else 3 if from_top == 2 else 2 if up > 1 else 1
            tone -= share > 0.78 or rng.random() < 0.08
            pixels[line - 1 - up, left + x] = (*HIDE[max(tone, 0)], 255)
        if round(high) and share > 0.86:
            pixels[line - round(high), left + x] = (*HIDE[2], 255)


def head(pixels, left, top, frame):
    for tones, horn in ((HORN, FAR_HORN), (HORN, NEAR_HORN)):
        for column, row, tone in horn:
            pixels[top + row, left + column] = (*tones[tone], 255)
    for row, line in enumerate(HEAD):
        for x, mark in enumerate(line):
            if mark != '.':
                colour = {'m': MUZZLE, 'e': HIDE[0], 'n': HIDE[0]}.get(mark) or HIDE[int(mark)]
                pixels[top + 7 + row, left + 3 + x] = (*colour, 255)
    pixels[top + 9, left + 11, :3] = HIDE[5]
    droop = (0, 0, 1, 0)[frame]
    for step in range(4):
        pixels[top + 9 + step // 2 + droop, left + 4 - step] = (*HIDE[3 if step < 2 else 2], 255)
        pixels[top + 10 + step // 2 + droop, left + 4 - step] = (*HIDE[1], 255)


def ringed(pixels, line, frame, seed):
    """The flood's broken white line where the beast parts it."""
    foot = np.flatnonzero(pixels[line - 2:line, :, 3].any(0))
    gaps = np.random.default_rng(seed).random(pixels.shape[1])
    for x in foot:
        for near in range(max(x - 2, 0), min(x + 3, pixels.shape[1])):
            if gaps[(near + frame * 3) % len(gaps)] < 0.6:
                pixels[line, near] = (*RING, 225)

    return picture_of(pixels)


def cow(frame):
    pixels = np.zeros((16, 50, 4))
    line = 14
    hump(pixels, 2, 23, 6, line, 4)
    head(pixels, 28, 0, frame)

    return ringed(pixels, line, frame, 7)


CALF = ['...343....',
        '.1343e44..',
        '1.133344m.',
        '..12233mn.',
        '...1122m..']


def calf(frame):
    """Her calf: a small round head with its ears out, no horns yet, and a little of its back."""
    pixels = np.zeros((10, 28, 4))
    line = 8
    hump(pixels, 1, 11, 3, line, 6)
    for row, marks in enumerate(CALF):
        for x, mark in enumerate(marks):
            if mark != '.':
                colour = {'m': MUZZLE, 'e': HIDE[0], 'n': HIDE[0]}.get(mark) or HIDE[int(mark)]
                pixels[3 + row - (frame == 2), 15 + x] = (*colour, 255)

    return ringed(pixels, line, frame, 8)


def swimmers():
    return {f'cut-{name}-{frame}': draw(frame) for name, draw in (('buffalo', cow), ('calf', calf)) for frame in range(FRAMES)}
