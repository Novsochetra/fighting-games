"""What lives in the dark of the Dig and the Gallery, each drawn a pixel at a time.

dress/dig-moth-0..2   a moon moth flat on the stone, her wings drawn in a little, her wings up as she flies: what sits on
                      the Dig's covers and leaves before a raider does, where the daylight zones have a dove
dress/dig-bat-0..2    a fruit bat asleep under a ledge, in his wings; he shifts, and one ear turns

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_dig_night.py
"""
import numpy as np

from sp_zone_dig_draw import save

MOTH = {
    'l': (208, 206, 168), 'p': (172, 172, 136), 'q': (136, 142, 116), 's': (112, 126, 112), 'd': (76, 94, 92),
    'k': (138, 88, 60), 'j': (92, 64, 52), 'r': (108, 72, 54), 'b': (200, 184, 146), 'c': (132, 116, 92), 'f': (142, 118, 86),
}
# her left half to the middle of her body: the right one is the same turned over, a tone down (`AWAY`)
AWAY = str.maketrans('lpqkb', 'psdjc')
OPEN = [
    '.......f...',
    '........f.b',
    '...kkkkk.bb',
    '.kklppppkkb',
    'kllppppppqb',
    '.llpprpppqb',
    '..llppppqqb',
    '...llppqqqb',
    '....llpppqc',
    '....lpppqq.',
    '....llppq..',
    '.....lppq..',
    '......lpq..',
    '......lp...',
    '.....lp....',
    '.....l.....',
]
DRAWN_IN = [
    '.......f...',
    '........f.b',
    '.........bb',
    '....kkkkkkb',
    '...kllpppqb',
    '...llpppqqb',
    '...llprppqb',
    '....llppqqb',
    '....llppqqc',
    '.....lppqq.',
    '.....lppq..',
    '.....llpq..',
    '......lpq..',
    '......lp...',
    '......lp...',
    '......l....',
]
RAISED = [
    '....kk.....',
    '...kllk....',
    '...llppk...',
    '....llppk..',
    '....llrppk.',
    '.....llppqb',
    '......lppqb',
    '.......lqqb',
    '......f..bb',
    '........lqb',
    '.......lpq.',
    '.......lpq.',
    '.......lp..',
    '........l..',
    '........l..',
    '...........',
]


def whole(half):
    return [row + row[-2::-1].translate(AWAY) for row in half]


BAT = {
    'l': (142, 112, 86), 'o': (104, 80, 66), 's': (70, 60, 58), 'd': (42, 48, 54), 't': (188, 132, 78),
    'h': (150, 98, 62), 'k': (92, 62, 48), 'e': (26, 30, 36), 'c': (160, 140, 112),
}
ASLEEP = [
    '...c..c....',
    '...ko.sk...',
    '..loossd...',
    '.lloosssd..',
    '.lolosssd..',
    '.loolsssdd.',
    '.loolsosdd.',
    '.loolssodd.',
    '.looolssdd.',
    '..loolssd..',
    '..loolsdd..',
    '...looldd..',
    '...ttthkd..',
    '...tthhk...',
    '...hehek...',
    '...khhk....',
    '..k.hk.k...',
    '..k....k...',
]
SHIFTED = ASLEEP[:3] + [
    'llooosssd..',
    'lolloosssd.',
    'loololssdd.',
    'loolosssdd.',
    '.loolssodd.',
    '.looolssdd.',
] + ASLEEP[9:]
LISTENING = ASLEEP[:-2] + [
    '..k.hkkk...',
    '..k........',
]


def drawn(rows, tones):
    out = np.zeros((len(rows), len(rows[0]), 4))
    for y, row in enumerate(rows):
        for x, key in enumerate(row):
            if key != '.':
                out[y, x] = (*tones[key], 255)

    return out


if __name__ == '__main__':
    for name, tones, poses in (('moth', MOTH, map(whole, (OPEN, DRAWN_IN, RAISED))), ('bat', BAT, (ASLEEP, SHIFTED, LISTENING))):
        for at, rows in enumerate(poses):
            save(drawn(rows, tones), f'dress/dig-{name}-{at}')
