"""What a raider hides behind, and the heaps like them that hide nobody: solid from the ground up, a
little taller than the hero."""
import numpy as np

from bm_props_bits import beam
from bm_props_matter import blank, drawn, lay, outlined, put
from bm_props_parts import draped, knot, petals, roped
from bm_props_shapes import disc, stone
from bm_props_roof import cracked
from bm_props_wood import bamboo, board, log
from bm_props_worn import chipped, shouldered, stained, sunlit


# the ends of four logs, none cut from the same tree: pale sawn wood, a ring off its middle, bark round it
ROLLERS = (
    ('..kkkkk..', '.kbbbbbk.', 'kbhhhooek', 'kbhhooomk', 'kbhommomk', 'kbhomhmmk', 'kbeommmek', '.keemmek.', '..kkkkk..'),
    ('..kkkkk..', '.kbbbbek.', 'kbhhhkoek', 'kbhhokomk', 'kbhookmmk', 'kbhmmomek', 'kbeohmmek', '.keemmek.', '..kkkkk..'),
    ('.kkkkk.', 'kbbbbek', 'kbhhoek', 'kbhmmek', 'kbomhek', 'keemeek', '.kkkkk.'),
    ('..kkkkk..', '.kbbbbek.', 'kbhhhooek', 'kbhommomk', 'kbhmhommk', 'kbhommmek', 'kbeoommek', '.keekeek.', '..kkkkk..'),
)
ROLLER_INKS = dict(k=('bark', 0.0), b=('bark', 0.5), e=('bark', 0.22), h=('new_timber', 0.96), o=('new_timber', 0.76), m=('new_timber', 0.56))


def rollers(out, foot, places):
    """Logs under a load: dark between them where the next row lies, daylight at the ground."""
    out.light[foot - 8:foot - 2, places[0] + 5:places[-1] + 5] = 0.0
    out.light[foot - 7:foot - 4, places[0] + 5:places[-1] + 5] = 0.2
    out.ink[foot - 8:foot - 2, places[0] + 5:places[-1] + 5] = 'bark'
    for rows, x in zip(ROLLERS, places):
        lay(out, drawn(rows, ROLLER_INKS), x, foot + 1 - len(rows))

    return out


def sledge():
    """A carved block on its way out of the temple, roped to a sledge on rollers, half under a tarp."""
    out = blank(50, 42)
    rollers(out, 41, (3, 14, 27, 38))
    put(out, stone(38, 26, 3), 'stone', 8, 2)
    lay(out, petals(38, 6), 8, 16)
    put(out, log(48, 7, 9, base=0.6), 'new_timber', 2, 26)
    lay(out, drawn(('.kkk.', 'khhok', 'khomk', 'khomk', 'khomm', '.kkmm'), {
        'k': ('new_timber', 0), 'h': ('new_timber', 0.92), 'o': ('new_timber', 0.7), 'm': ('new_timber', 0.5)}), 0, 21)

    tops = [6, 4, 3, 2] + [1 + (x > 14) for x in range(29)] + [2, 2, 3, 4, 5]
    foots = [round(np.interp(x, (0, 8, 20, 37), (20, 17, 13, 8)) + 1.2 * np.sin(x * 0.75)) for x in range(len(tops))]
    draped(out, tops, foots, 12, 'tarp', 7, 0)
    draped(out, [2] * 11, [10, 10, 11, 11, 11, 11, 10, 10, 9, 9, 9], 5, 'rust_cloth', 24, 0, base=0.44)

    for x in (13, 38):
        roped(out, x, 2, 28)
        knot(out, x - 1, 24)

    return outlined(out, but=('rope',))


# a krama knotted over an edge, its checks as big as they can be at this size, two tails with fringes
SCARF = ('..kkkkk...', '.krrwrrk..', 'krwrrrwrk.', 'krrrkkrrk.', '.kwrkrwrkk', '.krrkkrrrk', 'krrwk.kwrk', 'krwrk.krrk', 'krrrk.krwk', 'kwrrk.krrk',
         'krrwk.k.k.', 'k.k.k.....')
SCARF_INKS = dict(k=('krama', 0.0), r=('krama', 0.56), w=('tarp', 0.9))


# the cut end of a cane: its green skin, the pale wall of it, the hollow no darker
# than it must be, or a row of them is a row of eyes
CANE_END = ('.kkkkk.', 'kgggdek', 'kghhhmk', 'kghmnmk', 'kdhnnmk', 'kedmmek', '.kkkkk.')
CANE_INKS = dict(k=('bamboo', 0.0), g=('bamboo', 0.62), d=('bamboo', 0.42), e=('bamboo', 0.26), h=('straw', 0.96), m=('straw', 0.66),
                 n=('straw', 0.3))
# the pile from the ground up: canes along it (from, to, dry or green), and one layer laid across, its ends to us
PILE = ((0, 49, 'bamboo'), 'ends', (1, 50, 'straw'), (3, 48, 'bamboo'), (0, 46, 'bamboo'), (4, 50, 'straw'), (2, 47, 'bamboo'))


def cane_ends(out, y, left, count):
    """Cut ends side by side, one of them sunk between its neighbours."""
    for i in range(count):
        lay(out, drawn(CANE_END, CANE_INKS), left + i * 6, y + (i == count // 2))

    return out


def bamboo_stack():
    """Canes for the raiders' lookouts, one layer laid across to keep the rest from rolling; a krama left on it."""
    out = blank(52, 42)
    put(out, np.full((32, 40), 0.1), 'bamboo', 6, 8)
    y = 42
    for i, layer in enumerate(PILE):
        y -= 6 if layer == 'ends' else 5
        if layer == 'ends':
            cane_ends(out, y - 1, 2, 8)
            continue

        left, right, ink = layer
        put(out, bamboo(right - left, 6, 20 + i, base=0.58 - 0.02 * (i % 3)), ink, left, y - 1)

    beam(out, (30, 2.6), (51, 9.6), 5, 'bamboo', 5, base=0.62)
    for x, top in ((12, y - 1), (36, y + 1)):
        roped(out, x, top, 41, thick=2)
        knot(out, x - 1, 14)

    return lay(out, drawn(SCARF, SCARF_INKS), 18, y - 3)


HUB = ('..kkkk..', '.khhook.', 'khookmdk', 'kookkmdk', 'komkkmdk', 'kommmmdk', '.kmmddk.', '..kkkk..')
HUB_INKS = dict(k=('iron', 0.05), h=('iron', 0.95), o=('iron', 0.76), m=('iron', 0.56), d=('iron', 0.36))


def wheel(across, seed):
    """A solid wheel of three boards, an iron tyre and a hub."""
    out = put(blank(across, across), disc(across, seed, base=0.56), 'new_timber')
    middle = across // 2
    solid = ~np.isnan(out.light)
    for x in (middle - across // 5, middle + across // 5):
        out.light[1:-1, x] = np.where(solid[1:-1, x], 0.2, np.nan)
        out.light[1:-1, x + 1] = np.where(solid[1:-1, x + 1], out.light[1:-1, x + 1] + 0.14, np.nan)

    y, x = np.mgrid[0:across, 0:across]
    far = np.hypot(x - (across - 1) / 2, y - (across - 1) / 2)
    tyre = solid & (far > across / 2 - 2.2) & (out.light > 0.1)
    out.light[tyre] = np.where((x + y)[tyre] < across, 0.62, 0.34)
    out.ink[tyre] = 'iron'

    return lay(out, drawn(HUB, HUB_INKS), middle - 4, middle - 4)


def block_cart():
    """The cart that carries the temple away a block at a time, on two solid wheels."""
    out = blank(50, 42)
    put(out, log(40, 7, 8, base=0.2), 'new_timber', 4, 33)
    put(out, stone(40, 9, 4, base=0.12, wear=0), 'old_timber', 4, 26)
    put(out, stone(23, 21, 11, base=0.56), 'stone', 2, 1)
    put(out, stone(22, 15, 12, base=0.56), 'odd_stone', 23, 7)
    chipped(cracked(out, ((36, 8, 8),), 4), (2, 1, 4), (44, 7, 4), seed=3)
    stained(stained(out, 14, 3, 15, 5), 29, 9, 9, 6, 2)
    shouldered(sunlit(out, 5), 11, 12, 6, deep=3)
    put(out, board(50, 7, 21, base=0.62), 'new_timber', 0, 21)
    for x in (9, 34):
        roped(out, x, 1 if x < 20 else 7, 23)
        knot(out, x - 1, 20)

    for i, x in enumerate((2, 28)):
        lay(out, wheel(18, 30 + i), x, 24)

    return out
