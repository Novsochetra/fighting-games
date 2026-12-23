"""What a chisel leaves on the floor: one long flake, a wedge, and crumbs that skipped away to one side. Every
zone has a scatter of its own, so the same handful never lies in two places."""
from bm_props_matter import blank, drawn, lay

# a line only under them and on their right: ringed all round they are beads
FLAKES = (
    ('...hhho..', '.hhhooomk', 'hhooommdk', '.kkkkkkk.'), ('..hhhh...', 'hhhooomk.', '.kmmmddkk', '..kkkkk..'),
    ('.....hho.', '..hhhoomk', 'hhooommdk', '.kkkkkkk.'), ('hhhh.....', 'hhoooom..', '.kmoommdk', '..kkkkkk.'),
)
WEDGES = (
    ('...h..', '..hho.', '.hhomk', 'hhommk', '.kkkk.'), ('.hh...', 'hhom..', 'hoommk', '.kkkk.'), ('...hh.', '.hhomk', 'hoommk', '.kkkk.'),
    ('..h...', '.hho..', 'hhoomk', 'hommdk', '.kkkk.'),
)
CRUMBS = (('ho', 'mk'), ('h',), ('hm',), ('o',), ('ho.', 'omk'))
TONES = dict(h=0.84, o=0.66, m=0.48, d=0.32, k=0.1)

# by zone and kind: (its flake, where), (its wedge, where), then where its crumbs skipped to
SCATTERS = {
    ('moat', 0): ((0, 0), (1, 11), (17, 20, 24)),
    ('field', 0): ((1, 13), (0, 5), (0, 3, 23)),
    ('field', 1): ((2, 5), (3, 17), (0, 3, 15, 25)),
    ('roof', 0): ((3, 15), (2, 0), (7, 10, 25)),
    ('roof', 1): ((0, 9), (3, 0), (19, 22, 25)),
    ('pass', 0): ((2, 1), (0, 19), (11, 14, 17)),
    ('heap', 1): ((1, 16), (2, 7), (0, 4, 14)),
}


def chip(rows, ink):
    return drawn(rows, {letter: (ink, light) for letter, light in TONES.items()})


def strewn(out, foot, wedges, crumbs, inks):
    """Beside a stone that broke: wedges and crumbs on the row `foot`, each (which one, where)."""
    for shapes, places in ((WEDGES, wedges), (CRUMBS, crumbs)):
        for i, (which, x) in enumerate(places):
            piece = chip(shapes[which], inks[i % len(inks)])
            lay(out, piece, x, foot + 1 - piece.height)

    return out


def chips(zone, kind):
    out = blank(27, 6)
    (flake, at), (wedge, by), crumbs = SCATTERS[zone, kind]
    inks = ('stone', 'odd_stone') if kind == 0 else ('odd_stone', 'stone')
    things = [(FLAKES[flake], at, inks[0]), (WEDGES[wedge], by, inks[1])]
    things += [(CRUMBS[(i + at) % len(CRUMBS)], x, inks[i % 2]) for i, x in enumerate(crumbs)]
    for rows, x, ink in things:
        lay(out, chip(rows, ink), x, 6 - len(rows))

    return out
