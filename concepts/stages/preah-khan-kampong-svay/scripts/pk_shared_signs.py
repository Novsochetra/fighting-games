"""The small signs that somebody is here: what a raider carries over a cover (the Vine Raider's own machete in his
fist, cut out of his sheet as it is), and the myna that leaves it.

    ~/flux3-env/bin/python pk_shared_signs.py
"""
import numpy as np
from PIL import Image, ImageOps

from pk_sheet import OUT, clear, halved
from pk_shared_flames import drawn_with
from pk_shared_lib import alone, inked, painting, set_on
from pk_shared_save import save

# the Vine Raider's sheet: how wide a frame is, two of them as he stands and breathes, and his blade and fist in each
VINE_RAIDER = OUT.parents[1] / 'sprites/enemies/vineman.png'
FRAME, BREATHS, MACHETE = 128, (0, 2), (70, 28, 86, 48)
MYNA_SIZE = (26, 20)
STANDING = (5, 61, 40, 92)
PLUMAGE = {'k': '1c2228', 'd': '30383a', 's': '4e3c34', 'b': '7a5844', 'l': 'a07a5c', 'w': 'eae2cc', 'y': 'f0b84c'}
# the wings up, level and down, on one body: tail at the left, the yellow bill at the right
FLIGHT = (
    ('......kkk...........', '.....ksbk...........', '.....ksbbk..........', '......ksbbk.........', '......kwwbbk........',
     '.......kwwbbk.kkk...', '........kwbbkkdddk..', 'kk......ksbblbddyyy.', 'kwkkkkkkssbblbbddk..', '.kwsssssssbbllbkk...',
     '..kkkwwssssslbk.....', '.....kkkkkkkkk......'),
    ('....................', '....................', '....................', '....................', '....kkkkkkk.........',
     '...kbbbblbbkk.kkk...', '....kkwwwbbbbkdddk..', 'kk....kkwwbbbbddyyy.', 'kwkkkkkksbbblbbddk..', '.kwsssssssbbllbkk...',
     '..kkkwwssssslbk.....', '.....kkkkkkkkk......'),
    ('....................', '..............kkk...', '......kkkkkkkkdddk..', 'kk...kbblbbbbbddyyy.', 'kwkkksssbbblbbbddk..',
     '.kwssssskwwbbbbkk...', '..kkkwwskwwbbbk.....', '.....kkkkswbbk......', '........ksbbk.......', '.......ksbbk........',
     '.......kbbk.........', '.......kkk..........'),
)
# how much lower the last pose has its body in its own rows
BODY_DROP = 4


def standing_on(canvas, art):
    """In the middle of a frame, its feet on the last row."""
    width, height = canvas

    return set_on(clear(height, width), art, (width - art.shape[1]) // 2, height - len(art))


def machete(breath):
    """Turned as he is turned, to the hero coming from the left."""
    left, top, right, bottom = MACHETE
    sheet = Image.open(VINE_RAIDER).convert('RGBA')

    return ImageOps.mirror(sheet.crop((breath * FRAME + left, top, breath * FRAME + right, bottom)))


def perched():
    return standing_on(MYNA_SIZE, inked(alone(halved(painting('pk-life-birds', STANDING)))))


def flying(pose):
    """The body keeps its place from beat to beat; only the wing goes under it as it comes down."""
    bird = drawn_with(FLIGHT[pose], PLUMAGE)
    room = clear(BODY_DROP, bird.shape[1])

    return standing_on(MYNA_SIZE, np.concatenate([room, bird] if pose == 2 else [bird, room]))


def main():
    for i, breath in enumerate(BREATHS):
        machete(breath).save(OUT / f'road/tell-machete-{i}.png', optimize=True)
    birds = {'road/myna-0': perched(), **{f'road/myna-{i + 1}': flying(i) for i in range(3)}}
    save(birds, 14, hanging=tuple(birds))


if __name__ == '__main__':
    main()
