"""The raiders' work raft: the bamboo of the painting raft.png at its own pixels, planks left out of its
middle till it is as long as the game's, and on it a deck laid board by board, carved stones roped at
one end, a tied stack of boards at the other to step up on, and what its crew has left lying about."""
from bm_props_matter import blank, drawn, lay, put
from bm_props_parts import knot, mossed, petals, roped, shaded
from bm_props_shapes import stone
from bm_props_wood import board, twist
from bm_sets_boards import deck
from bm_sets_cut import LINE, columns, cut, lined, matter
from bm_sets_parts import bollard, lamp, over, pulley, stretched, with_ink

WIDE, DECK = 148, 54
# the painting's columns that are kept, a lashing in each
KEPT = ((9, 50), (84, 116), (201, 235), (272, 313))
POST = 76
# the boards of its deck, an old one or two among them, one gone over the second cane
BOARDS = (
    (9, '-'), (6, '^'), (11, '-'), (7, '-'), (12, 'o'), (5, '-'), (8, '-'), (6, '_'), (10, '^'), (7, '-'), (13, '-'), (6, 's'),
    (9, '-'), (5, 'o'), (11, '-'), (8, '^'), (6, '-'), (9, '-'),
)
# where its stack of boards begins, how many lie in it, and the clay lamp on the post's bracket
STACK, LAMP = 96, (63, 26)


def floats():
    whole = matter(cut('raft', (0, 40, 322, 63)), 'new_timber bamboo rope lotus moss')
    with_ink(whole, (32, 0, 322, 7), 'new_timber')
    kept = columns(whole, KEPT)
    keel = kept.ink[20] != 'rope'
    kept.light[21, keel], kept.ink[21, keel] = LINE, 'bamboo'

    return kept


def carved(wide, tall, seed):
    """A block of the causeway's own moulding: lotus petals under a plain worn lip."""
    out = put(blank(wide, tall), stone(wide, tall, seed, base=0.5), 'stone')
    band = petals(wide - 4, seed)

    return lay(out, band, 2, tall - band.height)


def stones():
    """Two of them, the upper drawn in; their tops are where a hero gets over a balk."""
    out = over((34, 25), (carved(34, 13, 5), 0, 12), (carved(28, 13, 8), 3, 0))
    mossed(out, 5, 0.34, 2)
    roped(out, 9, 0, 25)
    roped(out, 24, 0, 25)
    knot(out, 7, 14)

    return out


def stack():
    """Sawn boards tied in a stack, sixteen rows high: the step at the raft's other end."""
    out = blank(34, 17)
    for i, (x, wide, y) in enumerate(((0, 34, 11), (1, 31, 6), (2, 30, 0))):
        put(out, board(wide, 6 if i else 6, 60 + i, base=(0.5, 0.58, 0.66)[i]), 'new_timber', x, y)

    for x in (7, 24):
        roped(out, x, 0, 17, thick=3)

    return knot(out, 23, 5) and out


# a coil of wet rope, and a red krama dropped over the raft's edge
COIL = ('...kkkkkkkk...', '..kmrrmrrmdk..', '.kmkkkkkkkkdk.', 'krrmrrmrrmrrdk', 'kmkkkkkkkkkkdk', 'krmrrmrrmrrmdkkk', '.kkkkkkkkkkkkrmk')
COIL_INKS = dict(k=('rope', LINE), r=('rope', 0.8), m=('rope', 0.56), d=('rope', 0.34))
# its cloth is woven in a small check: two reds, a cream thread where they cross
KRAMA = (
    '...kkkkkkkkk...', '.kkrdrrrdrrrkk.', 'krrwdrrrwdrrdrk', 'krddddrddddrddk', 'kkkkkkkkkkkkkkk', 'krrdrrrdrrrdrrk', 'krdwdddwdddwddk',
    '.krdrrrdrrrkkk.', '.krdrrrdrrk....', '.kdwdddwddk....', '..krrrdrrrk....', '..krrrdrrk.....', '..r.w.d.r......', '..w.r.r........',
)
KRAMA_INKS = dict(k=('krama', 0.0), r=('krama', 0.66), d=('krama', 0.44), w=('lotus', 0.7))
# the arm the lamp stands on, and the peg it is held by
BRACKET = ('kkkkkkkkkkkk', 'kttttttttttt', 'kkkkkkkkbbbb', '......kbbbk.', '.....kbbbk..', '....kbbk....')
BRACKET_INKS = dict(k=('new_timber', LINE), t=('new_timber', 0.84), b=('new_timber', 0.5))


def raft():
    post = matter(cut('raft', (181, 20, 193, 47)), 'new_timber rope')
    out = blank(WIDE, DECK + 22)
    lay(out, floats(), 0, DECK - 1)
    lay(out, deck(BOARDS, 3, ropes=(44, 118)), 0, DECK - 1)
    shaded(out, (0, DECK + 7, WIDE, DECK + 9), 0.2)
    lay(out, stones(), 8, DECK - 25)
    lay(out, stack(), STACK, DECK - 17)
    lay(out, bollard(), 133, DECK - 16)
    lay(out, drawn(BRACKET, BRACKET_INKS), POST - 16, LAMP[1] + 8)
    lay(out, lamp(), LAMP[0] - 5, LAMP[1] + 1)
    lay(out, stretched(post, 3, 40), POST - 6, DECK - 34)
    lay(out, pulley(), POST - 8, DECK - 47)
    lay(out, drawn(COIL, COIL_INKS), 46, DECK - 8)
    lay(out, drawn(KRAMA, KRAMA_INKS), 82, DECK - 4)
    put(out, twist(9, 2).T, 'rope', 61, DECK - 2)

    return lined(out, but=('rope', 'krama', 'lotus'))
