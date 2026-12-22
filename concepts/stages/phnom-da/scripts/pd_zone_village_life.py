"""The village's own animals: the cat on the duck house flicks its tail, the duck in the door turns its
head and dabs at the sill, the buffalo and her calf swim under the floors with their heads held up."""
import numpy as np
from PIL import Image

from pd_art import home
from pd_zone_village_matter import INK, blank, lay, letters

# the cat's tail in its picture: left, top, right, foot
TAIL = (0, 7, 6, 11)
DUCK_INKS = {'k': INK, 'd': (38, 28, 30), 's': (138, 113, 79), 'y': (206, 181, 135), 'o': (226, 150, 60),
             'w': (214, 212, 196), 'g': (156, 158, 150)}
DUCKS = (
    ['........', '..ww....', '.wwkw...', '.wwwwoo.', '.gww....', '.wwww...', 'gwwwwg..', 'gwwwwwg.'],
    ['........', '..ww....', '.wkww...', 'oowww...', '..wwg...', '.wwww...', 'gwwwwg..', 'gwwwwwg.'],
    ['........', '........', '..ww....', '.wwkw...', '.wwwwoo.', '.gwwwo..', 'gwwwwg..', 'gwwwwwg.'],
)


def cat(lift):
    """The prowling cat from the paintings with its tail `lift` rows higher."""
    canvas = np.asarray(Image.open(home('dress/cat-prowling.png')).convert('RGBA')).copy()
    left, top, right, foot = TAIL
    tail = canvas[top:foot, left:right].copy()
    tail[:, 4:] = 0
    canvas[top:foot, left:right - 2] = 0

    return lay(canvas, tail, left, top - lift)


def duck(turn):
    return lay(blank(8, 8), letters(DUCKS[turn], DUCK_INKS), 0, 0)


HIDE = [(24, 22, 28), (48, 44, 50), (74, 68, 72), (102, 94, 94), (134, 124, 118)]
HORN = [(72, 62, 54), (206, 194, 164), (236, 228, 204)]
WET = (208, 220, 218)
GLOSS = (150, 152, 152)


def back(canvas, left, right, top, foot):
    """What shows of a beast's back: a long low rise, its shoulder the highest, wet light along it."""
    wide = right - left
    for x in range(wide):
        share = x / (wide - 1)
        rise = (foot - top) * (0.55 + 0.45 * np.sin(np.pi * (0.1 + 0.95 * share) ** 1.3)) * min(1, 5 * share + 0.2)
        for y in range(round(rise)):
            level = 2 + (y > rise - 3) - (y < 3) - (share < 0.12)
            canvas[foot - 1 - y, left + x] = (*HIDE[int(np.clip(level, 0, 4))], 255)
        if x % 11 not in (0, 7):
            canvas[foot - round(rise), left + x] = (*(WET if 0.2 < share < 0.92 else HIDE[4]), 255)
        if rise > 5 and x % 7 in (2, 3, 4):
            canvas[foot - round(rise) + 1, left + x] = (*GLOSS, 255)


COW_HEAD = [
    '.lhk..............',
    'lhk...............',
    'hhk...............',
    'hmk...............',
    'hhmk.......kk.....',
    '.hhmkk....kddk....',
    '..hhhmkkkkkhdk....',
    '...hhhhhhhhhmk....',
    '..eekkhhhhkmddk...',
    '.eeddkmmmddddddkk.',
    '..ekkdlmddwkddddsk',
    '...kdlmmdddddddssn',
    '..kdlmmdddddddssnn',
    '.kdlmmddddkkkkkkk.',
]
CALF_HEAD = [
    '.....hk....',
    '....khdkk..',
    '.eekdmmddk.',
    '.kekdmwkdsk',
    '..kdmmdddsn',
    '.kdmmddkkk.',
]
HEAD_INKS = {'k': HIDE[0], 'd': HIDE[2], 'm': HIDE[3], 'l': HIDE[4], 'e': HIDE[1], 'h': HORN[1], 's': (112, 98, 94),
             'n': (54, 44, 48), 'w': (214, 206, 184)}


def foam(canvas, chest, frame):
    """The water it pushes: a bright lip at the chest, two broken lines running back from it."""
    height, width = canvas.shape[:2]
    for x in range(width):
        if (x + frame * 3) // 5 % 3:
            canvas[height - 2, x] = (*WET, 230)
        if (x + frame * 4 + 6) // 7 % 3 == 0 and x < chest + 4:
            canvas[height - 1, x] = (*WET, 130)
    for x in range(chest + 5, min(width, chest + 13)):
        canvas[height - 3 + (x > chest + 9), x] = (*WET, 235 if (x + frame) % 4 else 150)


def swimming(head, size, spot, frame):
    """A beast swimming to the right, sunk to its back, its head up and rocking a row as it goes."""
    width, height = size
    canvas = blank(width, height)
    left, top = spot
    back(canvas, 1, left + 7, height - round(height * 0.42) + (frame == 2), height - 2)
    lay(canvas, letters(head, HEAD_INKS), left, top - (frame in (1, 2)))
    for y in range(height - 5, height - 2):
        for x in range(left + 1, left + 9):
            if canvas[y, x, 3] == 0:
                canvas[y, x] = (*HIDE[2 if x < left + 5 else 1], 255)
    foam(canvas, left, frame)

    return canvas


LIFE = {
    **{f'cow-swim-{i}': (lambda frame=i: swimming(COW_HEAD, (52, 19), (33, 3), frame)) for i in range(4)},
    **{f'calf-paddle-{i}': (lambda frame=i: swimming(CALF_HEAD, (30, 11), (18, 2), frame)) for i in range(4)},
    **{f'cat-watch-{i}': (lambda lift=i: cat(lift)) for i in range(3)},
    **{f'door-duck-{i}': (lambda turn=i: duck(turn)) for i in range(3)},
}
