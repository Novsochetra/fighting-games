"""What changes on her face, drawn by hand: small maps of inks laid on a painted head, by the pixels
of ap-moves.png. A dot leaves what is there, a line below clears it. These lie on her upright head;
the ones for her tipped head are in bm_ap_faces_tipped.
"""
from bm_ap_faces_tipped import TIPPED, TURNED
from bm_ap_inks import CLEAR, DIM_INKS, FACE_INKS, GOLD_INKS, HAIR_INKS

INK = {**dict(zip('01234567', HAIR_INKS)), **dict(zip('abcdef', FACE_INKS)), **dict(zip('pqr', DIM_INKS)), **dict(zip('uvwxyz', GOLD_INKS)), '_': CLEAR}

# each is (first column, first row, the map); a face is what several of them make
CLOSED = [
    (65, 42, ['cbdddddddbcc', 'cdddddddddcc', '0cddddddddc0', '.00cdddcc00c', '..b000000bcd', '..cbcbcbcde.']),
    (79, 43, ['.bcddcc', '.0cddcb', '.c00001', '.cbaabb']),
]
# on the way there and back: her lid lies over all but the low rim of the iris
HALF = [
    (64, 42, ['..cbddddddbcc', '.bcddddddddcc', '0000000000ecc', '.ccdee12421ecc']),
    (79, 42, ['.bcdccc', 'ccddddb', 'c000000', 'eee131b']),
]
# half shut as ever, but it is her prey she looks at: a pixel nearer to her nose
GLANCE = [
    (64, 44, ['0ccdeee10001cc', '.ccddee12421cc', '.dcccccbbbbbc.']),
    (79, 44, ['ccce101', 'eeee131', 'eccbbbb']),
]
# wide awake, a ghost's stare: her brows go up in an arch, her lids are highest over the iris and cut the top
# of it, and a pale light stands in the pupil
WIDE = [
    (65, 36, [
        '....0000.....c', '.pp0000000p.cd', 'p0pccccc000pcd', '.ccdddddcccpde', '.cbccccccbccde', '.cc000000ccbde',
        '.00c100100pcde', '00ff27020fpccd', 'pbff3003fcccde', '.cced45deccdee', '..cbbccccdeeee', '..dddddddeeeee',
    ]),
    (79, 36, [
        'eeed000.', 'eedp00c0', 'ec0pcccc', 'eecccccc', 'eecbbbcb', 'eec0000c', 'ecp10010', 'eep27020', 'eef3003b',
        'eedc45cb', 'eedcbbcb', 'eeedcccc',
    ]),
]
# squeezed shut with pain: her brows drawn down and together, two creases between them, the lids tight
TIGHT = [
    (64, 38, ['..0000000beeee', '..cccb00000bee', '..ccdddcb000ce', '..cddddddcccba', '..ccbbbbcccbcb', '..bcccccccbbce', '..00cccccca0ce',
              '..ba0000000bcd', '..cbcbbbbbcade', '..ddccccccddee']),
    (78, 37, ['eeeeccc.', 'eeeec000', 'eeeb000c', 'bec00bcc', 'aeecbcdc', 'beecbbbc', 'eeebccb0', 'eea0cca0', 'eec00000', 'eecbbbb.', 'eeccccc.']),
]
PARTED = [
    (72, 55, ['...cbbbc.', '..caaabac', '.ca11001c', '..b0001bc', '..cbbbbcc', '...cccc..']),
]
SMILE = [
    # her lines go gold with her skin, so none of them is an ink of her hair
    (76, 38, ['..........b', '.........aa', 'b.....aab..']), (78, 53, ['abca']),
    (72, 56, ['eceeeeeecc', 'eaceebbbac', 'eebaaaaabc', 'eeecbbbbcc', 'eeeedccccc']),
]

FACES = {
    'calm': [],
    'closed': CLOSED,
    'half': HALF,
    'glance': GLANCE,
    'wide': WIDE,
    'parted': WIDE + PARTED,
    'tight': TIGHT,
    'smile': CLOSED + SMILE,
}


def face_of(turn, name):
    """The maps of a face, on the head it is asked for."""
    return {'drift': TIPPED, 'turned': TURNED}.get(turn, FACES)[name]


def laid(grid, maps):
    out = grid.copy()
    for left, top, rows in maps:
        for y, row in enumerate(rows, start=top):
            for x, letter in enumerate(row, start=left):
                if letter != '.':
                    out[y, x] = INK[letter]

    return out
