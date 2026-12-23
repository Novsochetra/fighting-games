"""A lamp's flame as it burns down while her light is near, so nothing is ever warm on the wall without one: half of itself,
a bead on the wick, and then only the wick's ember with one thread of smoke going up from it.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 bm_scene_pass_flames.py

`fx/pass-flame-mid-0..3`, `-low-0..3` and `-ember-0..3`, laid on with the canvas's `lighter`, their feet where the whole
flame's is (beng-mealea-passages-flames.js).
"""
import numpy as np
from PIL import Image

from bm_art import save

INKS = dict(r='#e35a17', o='#fb9324', y='#ffc844', p='#fff096', w='#fffde2', d='#8a2f0c')
MID = (
    ('.......', '...o...', '...y...', '..ypo..', '..ppy..', '..ypy..'),
    ('.......', '.......', '..oy...', '..ypo..', '.oppy..', '..ypy..'),
    ('.......', '....r..', '...yo..', '..ypy..', '..ppy..', '..ypo..'),
    ('...r...', '.......', '...yo..', '..oyp..', '..ppy..', '..ypy..'),
)
LOW = (
    ('...o...', '..oyo..', '...y...'),
    ('.......', '..oyr..', '..oy...'),
    ('...r...', '...yo..', '...y...'),
    ('.......', '..ryo..', '...y...'),
)
WICK = ('.ror.', '..r..', '.drd.', '..r..')
# the thread: how high it goes, how far it leans to each side, and how pale it is where it leaves the wick
THREAD, LEANS, PALE = 24, 2.2, np.array((78, 92, 98))
FRAMES = 4


def colour(code):
    return [int(code[i:i + 2], 16) for i in (1, 3, 5)]


def drawn(rows):
    out = np.zeros((len(rows), len(rows[0]), 4), np.uint8)
    for y, line in enumerate(rows):
        for x, letter in enumerate(line):
            if letter in INKS:
                out[y, x] = (*colour(INKS[letter]), 255)

    return Image.fromarray(out)


def ember(turn):
    """The smoke climbs a fourth of its own wave a frame, broken where it thins, and is gone before the lamp's reach is."""
    wide = 9
    out = np.zeros((THREAD + 2, wide, 4), np.uint8)
    for up in range(THREAD):
        share = up / THREAD
        lean = LEANS * share * np.sin(up / 3.6 - turn * np.pi / 2) + 1.4 * share
        gone = (up + turn * 3) % 7 >= 7 - round(5 * share)
        if up > 1 and not gone:
            out[THREAD - 1 - up, round(wide // 2 + lean)] = (*(PALE * (1 - 0.72 * share)).round().astype(int), 255)

    for x, letter in enumerate(WICK[turn]):
        if letter in INKS:
            out[THREAD, wide // 2 - 2 + x] = (*colour(INKS[letter]), 255)

    return Image.fromarray(out)


if __name__ == '__main__':
    for turn in range(FRAMES):
        for name, picture in (('mid', drawn(MID[turn])), ('low', drawn(LOW[turn])), ('ember', ember(turn))):
            print(save(picture, f'backdrops/beng-mealea/fx/pass-flame-{name}-{turn}.png', soft=True))
