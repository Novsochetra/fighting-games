"""What the paintings lack on the lions' faces, drawn by hand: teeth and a tongue for a jaw that
opens, eyes that light, blink and go out, and the Watcher's chipped ear.

A drawing is rows of letters, each a colour of INK, set down with its first letter at a pixel of
the painting. A space leaves the painting as it is, a dot clears it.
"""
import numpy as np

from sp_lions_paint import CLEAR, nearest

INK = {
    'n': (8, 6, 27), 'b': (31, 35, 62), 'r': (61, 27, 31), 'm': (124, 44, 34), 't': (168, 72, 40),
    'c': (252, 245, 211), 's': (218, 183, 137), 'd': (150, 118, 90), 'a': (112, 80, 62),
    'o': (209, 97, 13), 'k': (240, 147, 41), 'y': (255, 206, 72),
}
FANGS = [
    'crcrc csc r',
    'src r cscrn',
    'n sn  csd n',
    'nnn nnsd nn',
    'nnnnnnd nnn',
]
# behind the lower lip while the jaw is shut
TONGUE = [
    '      cs   ',
    '   m  cs   ',
    ' mttmccs   ',
    'mttttmssd  ',
    'mttttttda  ',
    'rmmttmmrr  ',
    'rrrrrrrrr  ',
]
# the Watcher's back teeth, set on each other while its jaw is shut
CLENCHED = {'watch': ((82, 38), ['s s d d ', 'd s s s ', '  a d s '])}
# the near ear's tip broken off: the Watcher has stood under falling branches
CHIPS = {'watch': ((70, 6), ['add  ', 'nnaad', 'nssnn', 'nns  '])}
# each eye: where it is, and its rows lit, blinking, shut and gone out
EYES = {
    'roar': {'at': (89, 21), 'lit': ['nnnnnn', 'nckkoo', 'ryyykn', 'nokyon'], 'half': ['ndddan', 'ndsddn', 'noykon', 'nnoonn'],
             'shut': ['ndddan', 'ndssdn', 'nadddn', 'nnnnnn'], 'out': ['nnnnnn', 'nbbbbn', 'nbddbn', 'nnbbnn']},
    'watch': {'at': (87, 25), 'lit': ['nnnnnn', 'nkyykn', 'nyyyyk', 'nokkon'], 'half': ['ndddan', 'ndssdn', 'nkyykn', 'nnoonn'],
              'shut': ['ndddan', 'ndssdn', 'nadddn', 'nnnnnn'], 'out': ['nnnnnn', 'nbbbbn', 'nbddbn', 'nnbbnn']},
    'pounce': {'at': (145, 20), 'lit': ['nnnnnn', 'noykon', 'nyyykn', 'noykon']},
}


def drawn_on(part, rows, at, palette):
    """The part with a drawing laid on it, `at` counted from its own corner."""
    out = part.copy()
    x, y = at
    for j, row in enumerate(rows):
        for i, letter in enumerate(row):
            if letter == '.':
                out[y + j, x + i] = CLEAR
            elif letter != ' ':
                out[y + j, x + i] = nearest(np.array(INK[letter]), palette)

    return out


def with_eyes(part, painting, look, *, palette, pad):
    eye = EYES[painting]
    x, y = eye['at']

    return drawn_on(part, eye[look], (x + pad, y + pad), palette)
