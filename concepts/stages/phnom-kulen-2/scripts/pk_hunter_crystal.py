"""The Prism Hunter's crystal and light: plain cuts of ChatGPT's paintings (chatgpt/orders_3.py), toned to his evening,
through Pixelize on one sheet for one set of colours, laid out as the strips the game reads. Nothing is drawn.

    PYTHONDONTWRITEBYTECODE=1 ~/flux3-env/bin/python pk_hunter_crystal.py

One painted pixel is 4 wide, and is one of the sheet; the game shows two of them for each of its own.
"""
from PIL import Image

from pk_art import GAME, raw_path
from pk_calm import calm, share_alone
from pk_hunter_runs import endless, side_by_side
from pk_hunter_strips import PAINTED, Row, cleared, cuts_of, strip_of
from pk_hunter_tones import GLASS, LIGHT, SPENT, THREAD, toned
from pk_one_sheet import pixelized

COLOURS = 30
GRAIN = 0.12
WHOLE = (0, 1024)


def _across(points, y):
    return [(x, y) for x in points]


G, L, S = GLASS, LIGHT, SPENT
SPLASHES = (0, 228, 550, 842, 1140, 1536)
STRIPS = {
    'hunterCrystal': [Row('boss/fx-towers', WHOLE, 4, [0, 1, 2, 3], G)],
    'hunterCrack': [Row('boss/fx-warning-burst', (0, 330), 6, [0, 1, 2, 3, 4, 5], L)],
    'hunterEruption': [Row('boss/fx-warning-burst', (470, 1024), 5, [0, 1, 2, 3, 4], L)],
    # its first picture is the crystal still whole, which hunterCrystal has
    'hunterCrystalBreaks': [Row('boss/fx-break', WHOLE, 5, [1, 2, 3, 4], [L, G, G, G])],
    'hunterFan': [Row('boss/fx-fan', WHOLE, 2, [0, 1], G)],
    # out of the floor it would stand on: he cries it in the air
    'hunterCry': [Row('boss/fx-cry', (0, 826), 2, [0, 1], [L, G], [(357, 800), (1134, 800)])],
    'hunterCharge': [
        Row('boss/fx-charge-stab', (0, 480), 6, [0, 1, 2, 3, 4, 5], L,
            [(150, 285), (415, 300), (655, 285), (927, 292), (1185, 285), (1420, 303)]),
    ],
    'hunterMuzzle': [Row('boss/fx-muzzle-splash', (0, 480), 5, [0, 1, 2, 3, 4], L, _across([60, 245, 604, 935, 1244], 283))],
    'hunterSplash': [
        Row('boss/fx-muzzle-splash', (500, 1024), 5, [0, 1, 2], L, [(100, 718), (372, 718), (690, 712)], ends=SPLASHES),
    ],
    'hunterScorch': [Row('boss/fx-muzzle-splash', (500, 1024), 5, [3, 4], L, ends=SPLASHES)],
    'hunterStab': [
        Row('boss/fx-charge-stab', (480, 1024), 5, [0, 1, 2], [L, G, S]),
        Row('boss/fx-break', WHOLE, 5, [3, 4], S),
    ],
    'hunterLands': [
        Row('boss/fx-lands', (0, 520), 2, [0, 1], [L, G]),
        Row('boss/fx-lands', (520, 1024), 2, [0, 1], S),
    ],
    'hunterDust': [
        Row('boss/fx-wave', (0, 520), 3, [0, 1, 2], G, None, 150),
        Row('boss/fx-wave', (520, 1024), 3, [0, 1, 2], G, None, 150),
    ],
    # the first two of its row are the mirror still whole, larger than the one he has
    'hunterShatter': [
        Row('boss/fx-muzzle-splash', (500, 1024), 5, [0], L, [(100, 718)], ends=SPLASHES),
        Row('boss/fx-shatter-sign', (0, 470), 6, [2, 3, 4, 5], G,
            _across([145, 405, 655, 912, 1155, 1395], 244)),
    ],
    'hunterShine': [Row('boss/fx-shatter-sign', (470, 1024), 4, [0, 1, 2, 3], L, _across([192, 577, 948, 1330], 735))],
    'hunterLeak': [Row('boss/fx-leak', WHOLE, 4, [0, 1, 2, 3], L)],
    # no longer than his lance: what comes before it is cut off where his arm hides it
    'hunterThrust': [
        Row('boss/fx-thrust', rows, 1, [0], tones, [(1440, y)], ends=(760, 1536))
        for rows, tones, y in [((0, 258), L, 147), ((258, 560), L, 395), ((560, 800), G, 669), ((800, 1024), G, 900)]
    ],
}
# painting, the rows of it, and the row its light runs along
BEAMS = [
    ('boss/fx-beam', (0, 230), 140), ('boss/fx-beam', (230, 449), 360),
    ('boss/fx-beam', (690, 800), 750), ('boss/fx-thread', (800, 890), 849), ('boss/fx-thread', (890, 1024), 951),
]
AXIS, TALL = 34, 64


def beam_of(painting, rows, axis):
    """a strip of the whole width, its light on the same row in each"""
    strip = cleared(Image.open(raw_path(painting)))
    whole = Image.new('RGBA', (strip.width, TALL * PAINTED))
    part = strip.crop((0, rows[0], strip.width, rows[1]))
    whole.paste(part, (0, AXIS * PAINTED - (axis - rows[0])))

    return toned(whole, THREAD if painting == 'boss/fx-thread' else LIGHT), (round(strip.width / PAINTED), TALL)


def tones_for(row):
    return row.tones if isinstance(row.tones, list) else [row.tones] * len(row.takes)


def save(name, strip, size, anchor):
    strip.save(GAME / f'sprites/fx/{name}.png', optimize=True)
    print(f'  {name}: frame {size} x {strip.width // size[0]}, anchor {anchor}, alone {share_alone(strip):.3f}')


def save_beams(strips):
    strips = endless([calm(one, GRAIN) for one in strips])
    long = strips[0].width
    save('hunterBeam', side_by_side(strips), (long, TALL), (0, AXIS))
    down = [one.rotate(-90, expand=True) for one in strips]
    save('hunterBeamDown', side_by_side(down), (TALL, long), (TALL - AXIS, 0))


if __name__ == '__main__':
    named = [(name, cut) for name, rows in STRIPS.items() for row in rows for cut in cuts_of(row, tones_for(row))]
    beams = [beam_of(*beam) for beam in BEAMS]
    done = pixelized('hunter-crystal', [(cut.picture, cut.size) for _, cut in named] + beams, COLOURS, agent='Prism Hunter')
    for name in STRIPS:
        mine = [(calm(one, GRAIN), cut.anchor) for (key, cut), one in zip(named, done) if key == name]
        save(name, *strip_of([one for one, _ in mine], [anchor for _, anchor in mine]))
    save_beams(done[len(named):])
