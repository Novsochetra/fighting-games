"""More of what the camps keep things in, so that the fourteen jars of the road are not three: a slender ewer, a palm-sugar
pot under a tied leaf, a water pot with a krama round it, a jar under a plaited lid and a round pot with a small one
before it (all turned by `pk_breakables_ware.py`), roof tiles from the kiln in two stacks (`pk_breakables_tiles.py`),
and two bottle gourds on a cord, whole and broken. Used by `pk_breakables.py`.
"""
import math

from PIL import Image

from pk_breakables_ware import CLAY as WARE_CLAY, LINE, lipped, long_ewer, round_pot, small_pot, tall_jar, turned
from pk_breakables_tiles import tiles
from pk_props_lib import CLEAR, OUTLINE, ink, is_edge, outlined, trimmed

# the krama's two squares, each from shade to light, and its knot
CHECKS = (('5c2320', '93352a', 'b5493a'), ('8d7558', 'c9ab80', 'eed9ae'))
KNOT = {'w': 'f4e4bc', 'R': 'c65a44', 'r': '7a2c25'}
LEAF = [ink(code) for code in ('3a3624', '5c5634', '857a48', 'b0a062')]
SHELL = [ink(code) for code in ('3c2a1a', '644626', '8a6636', 'ae8848', 'cca85e', 'e6cc88')]
PITH, SEED = [ink(code) for code in ('a8906a', 'd2bf96', 'f0e4c0')], ink('5c4024')
ROPE = [ink('d8ae6c'), ink('8a6236')]


def ewer():
    """A twist of leaf stops its mouth."""
    pot = long_ewer()
    out = Image.new('RGBA', (pot.width, pot.height + 3), CLEAR)
    out.alpha_composite(pot, (0, 3))
    left = out.width // 2 - 7
    for x, y, tone in ((5, 0, 1), (7, 0, 2), (8, 0, 3), (5, 1, 1), (6, 1, 2), (7, 1, 3), (8, 1, 2), (4, 2, 0), (5, 2, 1), (6, 2, 2), (7, 2, 2), (8, 2, 3), (9, 2, 1)):
        out.putpixel((left + x, y), LEAF[tone])

    return out


def capped(pot, rows, inks, drop):
    """What closes a pot's mouth, laid over its lip."""
    out = Image.new('RGBA', (pot.width, pot.height + drop), CLEAR)
    out.alpha_composite(pot, (0, drop))
    left = (out.width - len(rows[0])) // 2
    for y, row in enumerate(rows):
        for x, letter in enumerate(row):
            if letter in inks:
                out.putpixel((left + x, y), inks[letter])

    return out


def sugar_pot():
    """A round pot, its mouth under a palm leaf tied down with cord."""
    rows = ('...kkkkkkkkkk...', '.kk122323322kk..', 'k11222333233211k', 'k0rRrrRrrRrrR00k', '.k01122121321k..', '.kk0.k01k.012k..')
    inks = {'k': LINE, 'r': ROPE[0], 'R': ROPE[1], **{str(i): tone for i, tone in enumerate(LEAF)}}

    return capped(round_pot(), rows, inks, 3)


def lidded_jar():
    """The tall jar of the camps under a plaited lid."""
    rows = ('....kkkkkk....', '..kk232323kk..', '.k1232323232k.', 'k012121232321k', '.kkkkkkkkkkkk.')
    inks = {'k': LINE, **{str(i): ink(code) for i, code in enumerate(('6e4a2a', '9c7440', 'c9a25c', 'ecd08c'))}}

    return capped(tall_jar(), rows, inks, 3)


def krama_pot():
    """A water pot with a krama tied round its belly, the knot at the right and its two ends hanging."""
    pot = turned([6, 6.5, 6.5, 5.2, 6, 7.8, 9, 9.7, 10, 10, 10, 9.7, 9, 8, 6.8, 5.8], WARE_CLAY)
    for y in range(6, 12):
        row = [x for x in range(pot.width) if pot.getpixel((x, y))[3]][1:-1]
        for place, x in enumerate(row):
            light = min(2, place * 3 // len(row))
            check = CHECKS[(x // 2 + y // 2) % 2]
            pot.putpixel((x, y), ink(check[max(0, light - (y == 11))]))
    for y, letters in enumerate(('.wR..', 'wRRw.', '.RwR.', '.R.wR', 'wR..R', '.r..w')):
        for x, letter in enumerate(letters):
            if letter in KNOT:
                pot.putpixel((14 + x, 7 + y), ink(KNOT[letter]))

    return lipped(pot, (1,), WARE_CLAY)


def pot_pair():
    """A round pot and a small glazed one before its shoulder."""
    big, small = round_pot(), small_pot()
    pair = Image.new('RGBA', (big.width + 10, big.height), CLEAR)
    pair.alpha_composite(big, (0, 0))
    pair.alpha_composite(small, (pair.width - small.width, pair.height - small.height))

    return pair


def shelled(out, middle, size, light=0.45):
    """A round of the gourd's shell, lit from the upper right, its outer pixels the line."""
    for y in range(out.height):
        for x in range(out.width):
            across, down = (x - middle[0]) / size[0], (y - middle[1]) / size[1]
            away = math.hypot(across, down)
            if away <= 1:
                lit = (across * 0.75 - down * 0.62) * 0.5 + light + (0.1 if (x * 3 + y * 5) % 7 == 0 else 0)
                out.putpixel((x, y), SHELL[max(0, min(5, round(lit * 5)))])


def gourd(lean=0):
    out = Image.new('RGBA', (19, 27), CLEAR)
    shelled(out, (9 + lean, 10), (3.6, 6))
    shelled(out, (9, 19), (7.6, 7.4), 0.5)
    out = outlined(out)
    for x in range(4 + lean, 15 + lean):
        if out.getpixel((x, 12))[3]:
            out.putpixel((x, 12), ROPE[x % 2])
            out.putpixel((x, 13), ink('3c2a1a'))
    # its stalk, cut and bent
    for x, y in ((9, 4), (9, 3), (10, 2), (11, 2)):
        out.putpixel((x + lean, y), SHELL[1])

    return trimmed(out)


def gourds():
    front, behind = gourd(), gourd(1)
    behind = behind.crop((0, 0, behind.width, 14)), behind.crop((0, 16, behind.width, behind.height))
    out = Image.new('RGBA', (front.width + 10, front.height), CLEAR)
    out.alpha_composite(behind[0], (10, out.height - behind[1].height - 14))
    out.alpha_composite(behind[1], (10, out.height - behind[1].height))
    out.alpha_composite(front, (0, 0))

    return trimmed(out)


def broken_gourds():
    """Two halves on their backs, pale inside with a few seeds, and a piece of the neck."""
    out = Image.new('RGBA', (36, 12), CLEAR)
    for middle, wide in ((9, 8.4), (25, 7.4)):
        for y in range(3, 12):
            for x in range(out.width):
                across, down = (x - middle) / wide, (y - 3) / 8.6
                if math.hypot(across, down) <= 1:
                    inner = math.hypot((x - middle) / (wide - 1.6), (y - 4) / 2.6) <= 1
                    tones = PITH if inner else SHELL
                    out.putpixel((x, y), tones[max(0, min(len(tones) - 1, round((across * 0.4 + 0.55 - (0 if inner else down * 0.3)) * (len(tones) - 1))))])
    out = outlined(out)
    for x, y in ((6, 5), (9, 4), (12, 5), (23, 5), (26, 4), (18, 11), (20, 10), (34, 11), (1, 11)):
        out.putpixel((x, y), SEED)
    for x, y in ((3, 2), (15, 2), (31, 2), (14, 1), (19, 2)):
        if is_edge(out, x, min(y + 1, 11)):
            out.putpixel((x, y), OUTLINE)

    return trimmed(out)


def pots():
    """In the order of the sheet's frames, from the eleventh on."""
    return [ewer(), sugar_pot(), krama_pot(), tiles(), gourds(), broken_gourds()]
