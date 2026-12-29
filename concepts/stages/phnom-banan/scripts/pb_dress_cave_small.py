"""Small things drawn by hand: candle stubs, incense, little bronze bells, water bowls, garlands,
frangipani on its twig, ferns and grass in the joints of the paving, hanging roots, fallen leaves.
"""
import numpy as np

from pb_dress_cave_draw import dot, inked, line
from pb_dress_cave_flame import lit
from pb_dress_cave_plants import fern, root, tuft
from pb_dress_cave_tools import canvas, moving, still

INK = {'d': (30, 26, 28), 'W': (255, 244, 208), 'c': (232, 204, 146), 's': (176, 140, 96),
       'B': (236, 190, 96), 'b': (178, 118, 52), 'u': (110, 68, 34), 'o': (240, 132, 36),
       'r': (182, 66, 34), 'g': (70, 120, 60), 'G': (136, 170, 74), 'f': (36, 74, 52),
       'y': (255, 206, 72), 'p': (253, 250, 232), 'w': (120, 186, 180), 't': (64, 128, 130)}

BOWL = ('dwwwwwwwwwwd', 'BBBBBBBbbbbu', '.BBbbbbbbuu.', '..Bbbbbbuu..', '...uuuuuu...', '..bbbbuuuu..')
BOWL_SMALL = ('dwwwwwwd', 'BBBBbbbu', '.BBbbuu.', '..bbbu..')
BELL = ('...uu...', '...uu...', '..bBBu..', '.bBBbbu.', '.bBbbbu.', '.bBbbbu.', 'bBBbbbuu', 'uuuuuuuu',
        '...dd...')
STUBS = ('.d....d...', '.W....W..d', '.cs.d.cs.W', 'dWs.W.cs.c', 'Wcs.cscsdc', 'Wcscccsscs', 'cccccsssss')
PETALS = ('...p.......p....', '.ppyp...p.ppy...', 'pypppp.pypppyp.p', 'spsppsssppspsspy')
LEAVES = ('.....bb.....g....', '..r.bBb...gGg..b.', 'uuruuuruuufgfuubu')
TWIG = ('....p.p.......', '...ppypp..p...', '....pyp..pyp..', '.gg..u....u...', 'gGGg.u..uuu.g.',
        '.gg.uuuuu...Gg', '.....u........', '.....u........')


def picture(rows):
    return inked(rows, INK)


def candles():
    out = {}
    for name, rows, wicks in (('cv-stubs', STUBS, ((1, 0), (6, 0), (9, 1))),
                              ('cv-stub-one', ('.d.', 'WWs', 'Wcs', 'Wcs', 'ccs'), ((1, 0),))):
        frames, spots = lit(picture(rows), wicks, 'candle')
        out[name] = moving(frames, 7, lit=spots, sink=1)

    return out


def joss(beats=6):
    """Three sticks in a bowl of ash, a thread of smoke wandering up from them."""
    frames = []
    for beat in range(beats):
        out = canvas(14, 34)
        for x, top in ((4, 18), (7, 15), (10, 19)):
            line(out, (7 + (x - 7) // 2, 29), (x, top), INK['r'])
            dot(out, x, top - 1, INK['y'])
        for step in range(13):
            x = 7 + int(round(np.sin((step + beat * 2.1) / 2.2) * (1 + step / 7)))
            if (step + beat) % 5:
                dot(out, x, 13 - step, (178, 196, 196))
        out.alpha_composite(picture(BOWL_SMALL), (3, 30))
        frames.append(out)

    return {'cv-joss': moving(frames, 9, sink=1)}


def bells():
    out = {}
    for length in (16, 32):
        frames = []
        for lean in (0, 1, 0, -1):
            frame = canvas(12, length)
            line(frame, (6, 0), (6 + lean, length - 10), INK['u'])
            frame.alpha_composite(picture(BELL), (2 + lean, length - 9))
            frames.append(frame)
        out[f'cv-bell-{length}'] = moving(frames, 26)

    return out


def garland(width, sag):
    """Marigolds threaded in a swag between two points, a tassel at each end."""
    out = canvas(width, sag + 9)
    for x in range(1, width - 1):
        share = x / (width - 1)
        y = int(round(1 + sag * 4 * share * (1 - share)))
        tone = INK['y'] if x % 3 == 0 else INK['o'] if x % 3 == 1 else INK['r']
        for down, colour in ((0, tone), (1, INK['o'] if x % 3 else INK['b']), (-1, INK['y'] if x % 6 == 0 else None)):
            if colour:
                dot(out, x, y + down, colour)
        dot(out, x, y + 2, INK['u'])
    for x in (1, width - 2):
        for y in range(2, 9):
            dot(out, x, y, INK['p'] if y % 3 == 0 else INK['o'])

    return out


def greenery():
    out = {}
    for name, width, height in (('cv-fern-small', 16, 11), ('cv-fern', 28, 20)):
        out[name] = moving([fern(width, height, sway) for sway in (0, 1, 0, -1)], 24, sink=1)
    for name, height in (('cv-tuft-5', 5), ('cv-tuft-9', 9), ('cv-tuft-14', 14)):
        out[name] = moving([tuft(height, sway, height) for sway in (0, 1, 2, 1)], 16, sink=1)

    return out


def still_things():
    out = {
        'cv-bowl': still(picture(BOWL), sink=1),
        'cv-bowl-small': still(picture(BOWL_SMALL), sink=1),
        'cv-petals': still(picture(PETALS), sink=1),
        'cv-leaves': still(picture(LEAVES), sink=1),
        'cv-frangipani': still(picture(TWIG), sink=1),
        'cv-garland-32': still(garland(32, 7)),
        'cv-garland-56': still(garland(56, 11)),
    }
    for length in (24, 48, 80):
        out[f'cv-root-{length}'] = still(root(length, length))

    return out


def small_pieces():
    out = {}
    for maker in (candles, joss, bells, greenery, still_things):
        out |= maker()

    return out
