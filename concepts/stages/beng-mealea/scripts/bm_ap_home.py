"""Her end: with her hair drawn in round her and all of her in the colours of a lamp's light she grows
small, still herself (bm_ap_small), down to a bead no bigger than a firefly's glow. It is what goes home through
the gate."""
import numpy as np

from bm_ap_inks import CLEAR, GOLD_INKS, SOFT_INKS, WARM_INKS

INK = {**dict(zip('0123', WARM_INKS)), **dict(zip('abcdef', GOLD_INKS)), 'm': SOFT_INKS[0], 'n': SOFT_INKS[1]}

# the same outline of light alone, a lamp's flame hung upside down: a little darker still where her hair was
EMBER = [
    '.....bbbbb.....', '...bbcccccbb...', '..bccddddddcb..', '.bccddeeeeddcb.', '.bcddeeeeeedcb.', 'bccdeefffeeedcb',
    'bcddeefffffeedb', 'bcdeefffffffedb', 'bcdeefffffffedb', 'bcdeefffffffedb', 'bcdeefffffffedb', 'bcddeefffffeedb',
    'bccdeeefffeeecb', '.bcddeeeeeeedb.', '.bccddeeeeedcb.', '..bccddeeeddb..', '..bbccdddddcb..', '...bbccdddcb...',
    '....bbccccb....', '.....bbccb.....', '......bbb......', '.......b.......', '.......b.......',
]
BEAD = ['...ccc...', '.ccdddcc.', '.cdeeedc.', 'cdefffedc', 'cdefffedc', 'cdefffedc', '.cdeeedc.', '.ccdddcc.', '...ccc...']


def mapped(grid, rows, left, top):
    for y, row in enumerate(rows, start=top):
        for x, letter in enumerate(row, start=left):
            if letter != '.':
                grid[y, x] = INK[letter]


def drawn_small(rows, on=None):
    """A map with the pixel of it that lies `on` the middle of her face, or else its own middle."""
    column, row = on or (len(rows[0]) // 2, len(rows) // 2)

    def drawn(size, middle):
        grid = np.full(size[::-1], CLEAR)
        mapped(grid, rows, middle[0] - column, middle[1] - row)

        return grid

    return drawn
