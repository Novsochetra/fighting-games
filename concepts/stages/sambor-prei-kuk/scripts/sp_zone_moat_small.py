"""The court's small things in the zone's own tones: two that wear a broken black outline as the other zones
have them, and two ends for the treads up to the north gate, which all broke off alike:

    dress/mo-hare-0, -1.png        a hare sitting up by the candles, and one ear turned
    dress/mo-oil-lamp-0..2.png     `oil-lamp`, its black a dark clay that still holds its edge in its own glow
    dress/mo-tread-chips.png       the corner of a tread broken off and lying in the notch
    dress/mo-tread-moss.png        moss hung over the end of one
    dress/mo-slab-west, -east.png  one coping stone of either deck slipped in its bed, so no coping runs dead level;
                                   cut from the coping's own stones (again after sp_kits.py)

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_moat_small.py      (again after sp_lamps.py)
"""
import sys

import numpy as np
from PIL import Image

from sp_zone_moat_bits import unblacked
from sp_zone_moat_lib import GAME, rgb

DRESS = GAME / 'dress'
FUR = {
    'o': '#4a352c', 's': '#6b503c', 'b': '#8f6e4c', 'l': '#b8946a', 'p': '#e0c89c', 'e': '#c08468', 'k': '#2e2622', 'w': '#f0e2c0',
}
EARS = ['.......oo.oo...', '......oleolbo..', '......oleolbo..', '......oleolbo..', '.......oleobo..', '.......olbbbo..']
TURNED = ['..........oo...', '.........olbo..', '....oooo.olbo..', '...oleeloolbo..', '....oolleobbo..', '.......olbbbo..']
SITTING = [
    '.......olbbbbo.', '.......olbkbbbo', '...ooooobbbbbpo', '..olllllbbbbpo.', '.ollbbbllbppo..', '.olbbbbblbppo..', 'olbbssbbbbbpo..',
    'wlbsbbsbbbbpo..', 'wwosbbbsobbpo..', '.osssbbsobobbo.', '.ooooooooo.ooo.',
]

STONE = {'p': '#e6daa2', 'q': '#c2b484', 's': '#978670', 't': '#6c6a62', 'c': '#465e66', 'd': '#22323a'}
CHIPS = [
    '...pppq.......', '.ppqqssq......', 'pqqssscst.....', '.ssssstctd....', '..stsstcdd.p..', '...ttcdddpqqs.', '....dddpqsscst',
    '......dsssttcd', '.......ddcddd.',
]
GREEN = {'l': '#b9b264', 'm': '#8d8f4a', 'o': '#666c3a', 'd': '#3e4c36'}
MOSS = [
    '..llll........', '.lmmlmll......', 'lmmommlmml....', 'mmomdmmommml..', '.omdommdmomml.', '..odmoodommomm', '...ddomdoomdm.',
    '.....dodmod.m.', '......dod.o.o.', '.......do.m...', '........o.....', '........m.....',
]


def drawn(rows, tones=FUR):
    out = np.zeros((len(rows), len(rows[0]), 4), np.uint8)
    for y, row in enumerate(rows):
        for x, tone in enumerate(row):
            if tone in tones:
                out[y, x] = (*rgb(tones[tone]), 255)

    return Image.fromarray(out, 'RGBA')


def lamp(frame):
    painted = Image.open(DRESS / f'oil-lamp-{frame}.png').convert('RGBA')
    solid = painted.getchannel('A').point(lambda share: 255 if share == 255 else 0)
    # its clear shadow stays as it is
    painted.paste(unblacked(painted, '#2a1719', floor=26), (0, 0), solid)

    return painted


# the first row of the zone's own ground picture is its coping, laid from this row down
COPING_ROWS = (13, 27)


def slab(left, right, lean):
    """the coping between two columns with its far end `lean` px up out of its bed: a step at a time, dark in the joint
    it opened at either end and in the gap under it"""
    ground = np.asarray(Image.open(GAME / 'top-sp-moat.png').convert('RGBA'))
    stone = ground[COPING_ROWS[0]:COPING_ROWS[1], left:right].copy()
    # only the stone itself: no grass over it, no soft shade under it
    stone[..., 3][stone[..., 3] < 255] = 0
    height, width = stone.shape[:2]
    out = np.zeros((height + abs(lean), width, 4), np.uint8)
    for x in range(width):
        share = x / (width - 1) if lean > 0 else 1 - x / (width - 1)
        up = round(abs(lean) * share)
        out[abs(lean) - up:abs(lean) - up + height, x] = stone[:, x]
        foot = np.flatnonzero(out[:, x, 3])
        if len(foot):
            out[foot[-1]:foot[-1] + 1 + up, x] = (*rgb(STONE['d']), 255)
            if x in (0, width - 1):
                out[foot[0] + 1:foot[-1], x] = (*rgb(STONE['d']), 255)

    return Image.fromarray(out[np.flatnonzero(out[..., 3].any(axis=1))[0]:], 'RGBA')


PIECES = {
    'mo-hare-0': lambda: drawn(EARS + SITTING), 'mo-hare-1': lambda: drawn(TURNED + SITTING),
    **{f'mo-oil-lamp-{frame}': lambda frame=frame: lamp(frame) for frame in range(3)},
    'mo-tread-chips': lambda: drawn(CHIPS, STONE), 'mo-tread-moss': lambda: drawn(MOSS, GREEN),
    'mo-slab-west': lambda: slab(88, 114, 2), 'mo-slab-east': lambda: slab(209, 233, -2),
}

if __name__ == '__main__':
    for name, made in PIECES.items() if len(sys.argv) < 2 else [(name, PIECES[name]) for name in sys.argv[1:]]:
        image = made()
        image.save(DRESS / f'{name}.png', optimize=True)
        print(name, image.size)
