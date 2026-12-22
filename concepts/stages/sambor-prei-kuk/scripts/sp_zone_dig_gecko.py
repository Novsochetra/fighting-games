"""The gecko on the walls, head up, from above: a flat head on a neck, a belly between four splayed legs with their
toes on the brick, a tail that curls. It was a painting turned on its side, its feet lost in black.

dress/gecko-0..2   at rest, its head turned, its tail's tip over

Run after sp_life.py: ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_dig_gecko.py
"""
import numpy as np

from sp_zone_dig_draw import save

TONES = {
    'l': (168, 172, 122), 'o': (124, 136, 96), 's': (78, 98, 84), 'd': (40, 60, 62),
    'e': (28, 44, 50), 'f': (138, 144, 104), 'a': (188, 150, 96),
}
HEAD = [
    '......lo......',
    '.....lloo.....',
    '.....eloe.....',
    '.....lloo.....',
    '......los.....',
]
TURNED = [
    '....llo.......',
    '...eloos......',
    '...lloes......',
    '....loos......',
    '......los.....',
]
BODY = [
    '.ff...los..f..',
    '..ff.lloos.ff.',
    '...ffllaosff..',
    '....dlloosd...',
    '.....laoos....',
    '.....lloos....',
    '....dllaosd...',
    '..ffflloosff..',
    '.ffd..los.dff.',
    '..f...los...f.',
]
TAIL = [
    '......los.....',
    '.......os.....',
    '.......os.....',
    '......osd.....',
    '.....osd......',
    '.....os.......',
    '.....osd......',
    '......os......',
    '.......d......',
]
CURLED = [
    '......los.....',
    '.......os.....',
    '.......osd....',
    '........os....',
    '........os....',
    '.......osd....',
    '......osd.....',
    '.....os.......',
    '.....d........',
]


def drawn(rows):
    out = np.zeros((len(rows), len(rows[0]), 4))
    for y, row in enumerate(rows):
        for x, key in enumerate(row):
            if key != '.':
                out[y, x] = (*TONES[key], 255)

    return out


if __name__ == '__main__':
    for at, rows in enumerate((HEAD + BODY + TAIL, TURNED + BODY + TAIL, HEAD + BODY + CURLED)):
        save(drawn(rows), f'dress/gecko-{at}')
