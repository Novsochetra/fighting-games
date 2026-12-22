"""The hoopoe of the dry forest, that walks the ground and pecks. The dove is the sign of a raider in hiding, so the
bird that means nothing is another one.

    dress/fo-hoopoe-0..3.png   standing, its crest up, its head down, its bill in the ground

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_forest_hoopoe.py
"""
from scipy import ndimage

from sp_zone_forest_ink import canvas, put, rgba, saved

INKS = {
    'k': '1d2224', 'd': '6e3f2a', 'c': 'c07a48', 'l': 'dc9c64', 'p': 'ecc490', 'w': 'e8dcb8', 's': '3c4648', 'g': '4e4238',
}
STANDING = [
    '....................',
    '....................',
    '...........kk.......',
    '........kllckk......',
    '.......dcclpcc......',
    '........dcclpck.....',
    '..........cckckkkkk.',
    '..........lcc.....kk',
    '.........lcccd......',
    '......wwklcccd......',
    '....kkkkwllcd.......',
    '...wwwwkkkccd.......',
    '.kkkkkwwwkpd........',
    'kkskkk.wwpp.........',
    '.k.......g..........',
    '.........g..........',
    '........gg.g........',
]
CREST = {
    1: '..........k.k.......', 2: '........k.lkl.k.....', 3: '.......klkclcklk....', 4: '........lclclclc....', 5: '.........lcccpck....',
}
STOOPING = [
    '....................',
    '....................',
    '....................',
    '....................',
    '....................',
    '....................',
    '.......kww..........',
    '.....kwwkkcccd......',
    '...kkkwwwkcccclk....',
    '..wwwkkkwwccclcclk..',
    '.kkkkwwwk.dddkcccck.',
    'kkskkk..g...d.kcck..',
    '.k......g......kk...',
    '........g.......k...',
    '.........g......kk..',
    '.........g.......k..',
    '........gg.g........',
]
PECKING = {
    8: '...kkkwwwkcccck.....', 9: '..wwwkkkwwccclck....', 10: '.kkkkwwwk.dclcclk...', 11: '.kskkk..g..dkccclk..',
    12: '.kk.....g...ckckck..', 13: '........g.....kk....', 14: '.........g.....kk...', 15: '.........g......k...', 16: '........gg.g....k...',
}


# round the white of its wing and tail, which the pale wood behind it would take
EDGE = '94806a'


def edged(array):
    white = (array[..., :3] == rgba(INKS['w'])[:3]).all(axis=-1) & (array[..., 3] > 0)
    beside = ndimage.binary_dilation(white) & (array[..., 3] == 0)
    array[beside] = rgba(EDGE)

    return array


def drawn(rows):
    array = canvas(20, len(rows))
    for y, row in enumerate(rows):
        for x, ink in enumerate(row):
            if ink != '.':
                put(array, x, y, INKS[ink])

    return edged(array)


def changed(rows, others):
    return [others.get(y, row) for y, row in enumerate(rows)]


if __name__ == '__main__':
    poses = [STANDING, changed(STANDING, CREST), STOOPING, changed(STOOPING, PECKING)]
    for number, rows in enumerate(poses):
        assert all(len(row) == 20 for row in rows), number
        saved(drawn(rows), f'dress/fo-hoopoe-{number}.png')
