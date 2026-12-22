"""The birds that sit on what the rafts pass, drawn a size down from the zone's own (`egret`, `kingfisher`), so the
stumps and the nest under them look as large as they are.

    ~/ComfyUI-Installs/ComfyUI/ComfyUI/.venv/bin/python3 sp_zone_raft_birds.py
"""
import numpy as np
from PIL import Image

from sp_art import save

TONES = {
    'W': (255, 248, 226), 'c': (238, 226, 194), 's': (164, 196, 184), 'b': (92, 142, 150), 'k': (28, 80, 104),
    'o': (226, 164, 54), 'r': (178, 84, 28), 'l': (56, 40, 50),
    'T': (36, 156, 176), 't': (20, 112, 138), 'n': (18, 54, 84), 'O': (230, 130, 42), 'R': (190, 82, 26), 'w': (238, 226, 200), 'g': (92, 76, 64), 'd': (52, 60, 72),
}
HEAD = ['......kbb.......', '.....kWWWb......', '.....bWkWoooo...', '......bbWrr.....', '........Wb......', '.......WWb......']
# at rest: the neck folded in an S on its breast, the beak as thin as ever
TUCKED = [
    '................', '................', '................', '......kbb.......', '.....kWWWb......', '.....bWkWoooo...', '......bWWr......',
    '.......sWWb.....', '...bb.bsWWWb....', '..bWWcWbsWWb....', '..WWWcWWWbs.....',
]
BODY = [
    '......bWb.......', '......WWb.......', '.....kWWWb......', '...bbWcWWWs.....', '..bWWcWWWcsb....', '..WWcWWWccs.....', '.bWcWWccssb.....',
    '.WWcWccssb......', 'bWcWccssb.......', 'bccccsb.........', 'bbss.bl.........', '.b....l.........', '.....ll.........', '......l.........',
    '......lll.......',
]
FISHER = ['..tnt.....', '.tTtTn....', '.tTtTndddd', '.nOwnnn...', '.OwwnT....']
PERCHED = ['.OOOnTn...', '.OOOntTn..', '.OOORnTn..', '.ROORRnn..', '..RRRRRn..', '.g.gRRnt..', '.......nt.']


def drawn(rows):
    out = np.zeros((len(rows), len(rows[0]), 4), np.uint8)
    for y, row in enumerate(rows):
        for x, tone in enumerate(row):
            if tone in TONES:
                out[y, x] = (*TONES[tone], 255)

    return Image.fromarray(out, 'RGBA')


def slid(rows):
    return [('.' + row)[:-1] for row in rows]


FRAMES = {
    'egret-small-0': HEAD + BODY,
    # its head goes out over the water, and then back between its shoulders
    'egret-small-1': slid(HEAD[:4]) + HEAD[4:] + BODY,
    'egret-small-2': TUCKED + BODY[5:],
    'kingfisher-small-0': FISHER + PERCHED,
    'kingfisher-small-1': ['.' * 10, *FISHER[:3], FISHER[4], *PERCHED],
}

if __name__ == '__main__':
    for name, rows in FRAMES.items():
        save(drawn(rows), f'backdrops/sambor-prei-kuk/dress/{name}.png', 16)
        print(name, len(rows[0]), len(rows))
