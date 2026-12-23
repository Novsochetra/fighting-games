"""Pictures for whatever the mission's data names that no artist has made yet: some decks, the thorn
fence, the rides' walls, the hoist and tile kits. It never writes over a picture that is there.

    ~/flux3-env/bin/python bm_stand_ins.py
"""
import numpy as np
from PIL import Image

import bm_props_decks as decks
from bm_art import (
    fitted, onto, palette_of, save, shrunk, snapped, toward, trimmed, without_black, without_purple,
)
from bm_inks import OUTLINE, SHADE, inks
from bm_props_bits import beam
from bm_props_matter import blank, lay, outlined, painted, put
from bm_props_parts import knot, mossed, patched, shaded
from bm_props_shapes import stone
from bm_props_wood import board, log, upright
from bm_save import GAME, home_of

ROOT = 'backdrops/beng-mealea'


def boardwalk(width, posts, ink='new_timber'):
    """A deck of planks on posts, each (x, how far it stands down): the ground under it is never level."""
    out = blank(width, max(tall for _, tall in posts) + 1)
    for i, (x, tall) in enumerate(posts):
        put(out, upright(board, 8, tall - 6, 40 + i, base=0.54 - 0.04 * (i % 2)), ink, x, 7)
        if tall > 40:
            beam(out, (x + 9, 26), (min(width - 2, x + 21), 13), 4, ink, 7 + i, base=0.42)

        put(out, stone(12, 5, 50 + i, base=0.5, wear=0), 'stone', x - 2, tall - 4)

    put(out, board(width - 2, 6, 45, base=0.54), ink, 1, 6)
    shaded(out, (2, 12, width - 2, 15), 0.24)
    decks.plank_ends(out, width, 3, ink=ink)
    for x, _ in posts:
        knot(out, x + 1, 8)

    return outlined(out, but=('rope',))


def column(tall):
    out = put(blank(18, tall), stone(18, 9, 4, base=0.62), 'stone')
    for i, y in enumerate(range(8, tall, 13)):
        put(out, stone(14, min(14, tall - y), 9 + i, base=0.52 - 0.03 * i), 'odd_stone' if i % 3 == 1 else 'stone', 2, y)

    return outlined(patched(mossed(out, 5, 0.6), 3, 3))


def pillar(tall, seed):
    """A square pillar of the court, no wider than the stretch of the Ap's hair it stops."""
    out = put(blank(14, tall), stone(14, 7, seed, base=0.6), 'stone')
    for i, y in enumerate(range(6, tall - 3, 15)):
        put(out, stone(11, min(16, tall - y), seed + 9 + i, base=0.5 - 0.02 * i), 'odd_stone' if i % 3 == 2 else 'stone', 1 + i % 2, y)

    return outlined(patched(mossed(out, seed, 0.6), 3, seed))


def lone_length(width, tall, feet, seed):
    """A length of the old causeway left standing by itself: its paving, a ragged course under it and
    the columns at `feet`, which go on down into the water."""
    out = blank(width + 2, tall)
    for x in feet:
        for i, y in enumerate(range(18, tall, 13)):
            put(out, stone(13, min(14, tall - y), seed + x + i, base=0.5 - 0.03 * i), 'odd_stone' if i == 1 else 'stone', x, y)

    for i, x in enumerate(range(1, width - 6, 17)):
        wide, high = min(17, width - x), (13, 9, 15, 11)[(i + seed) % 4]
        put(out, stone(wide, high, seed + 20 + i, base=0.46), 'odd_stone' if i % 4 == 2 else 'stone', x, 7)

    for i, x in enumerate(range(0, width, 24)):
        put(out, stone(min(25, width + 2 - x), 8, seed + 40 + i, base=0.63), 'stone', x, 0)

    return outlined(patched(mossed(out, seed, 0.6), 4, seed))


def trunk():
    out = put(blank(116, 22), log(112, 18, 4, base=0.6, streak=0.2), 'bark', 2, 2)
    beam(out, (18, 6), (6, 0), 5, 'bark', 5)
    beam(out, (100, 18), (113, 21), 5, 'bark', 6)

    return outlined(mossed(out, 4, 0.5, 4, only=('bark',)))


def held_stone():
    return outlined(patched(mossed(put(blank(50, 17), stone(50, 17, 21, base=0.6), 'stone'), 2, 0.6), 4, 3))


def stump():
    out = blank(34, 33)
    for i, (x, y, wide, tall) in enumerate(((0, 0, 34, 10), (3, 9, 28, 12), (1, 20, 32, 13))):
        put(out, stone(wide, tall, 30 + i, base=0.6 - 0.05 * i), 'odd_stone' if i == 1 else 'stone', x, y)

    return outlined(patched(out, 7, 3))


DECKS = {
    'column-low': (lambda: column(46), 'moat'),
    'column-high': (lambda: column(54), 'moat'),
    'boardwalk-176': (lambda: boardwalk(176, ((4, 56), (52, 64), (98, 56), (140, 64), (164, 64))), 'field'),
    'high-deck-208': (lambda: boardwalk(208, ((4, 64), (54, 64), (102, 64), (150, 64), (196, 64))), 'field'),
    'trunk-96': (trunk, 'roof'),
    'root-stone-48': (held_stone, 'roof'),
    'tower-stump-32': (stump, 'roof'),
    # a length of the causeway alone in the moat, its broken end a step down
    'lone-length-80': (lambda: lone_length(80, 66, (8, 34, 60), 3), 'moat'),
    'lone-length-32': (lambda: lone_length(32, 50, (10,), 6), 'moat'),
    # what is left of two pillars of the cloister, over the hall's floor and over the step before it
    'pillar-stub-24': (lambda: column(24), 'pass'),
    'pillar-stub-32': (lambda: column(32), 'pass'),
}


# the two pillars of the court that stop the Ap's hair
DRESS = {'heap-pillar-0': (lambda: pillar(66, 2), 'heap'), 'heap-pillar-1': (lambda: pillar(51, 7), 'heap')}


def thicket(share, seed):
    """Pale thorn canes crossing at every angle, `share` of a man high, a hooked thorn at every joint."""
    out = blank(40, 42)
    random = np.random.default_rng(seed)
    for i in range(10):
        foot = 5 + i * 3.3
        lean = random.uniform(5, 15) * (-1 if i > 4 else 1) * (1.7 - share)
        tall = 39 * share * random.uniform(0.72, 1)
        tip = (np.clip(foot + lean, 3, 36), 41 - tall)
        beam(out, (foot, 40), tip, 3.2, 'bamboo' if i % 3 else 'straw', i, base=0.56 + 0.03 * (i % 4))
        for step in (0.35, 0.6, 0.85):
            x, y = foot + (tip[0] - foot) * step, 41 - tall * step
            side = -1 if (i + int(step * 20)) % 2 else 1
            beam(out, (np.clip(x, 2, 37), y), (np.clip(x + 5 * side, 1, 38), max(1, y - 3)), 1.5, 'straw', i, base=0.95)

    return outlined(out)


def shaft(rows, tall, zone):
    wall = snapped('shaft-heap', width=384, keyed=False).crop((0, rows[0], 384, rows[1]))
    clean = without_purple(without_black(toward(wall, SHADE[zone], 0.18), OUTLINE[zone]))

    # folding mixes a few plums back in
    return without_purple(onto(fitted(clean, 384, tall), palette_of([clean], 30)))


def hoist():
    whole = trimmed(snapped('hoist-r2b'))
    wood = without_black(onto(whole, palette_of([whole], 24)), OUTLINE['pass'], below=80)

    return shrunk(onto(wood, inks('new_timber', 'bamboo', 'rope', 'bronze', 'clay', zone='pass')), width=100)


def write(path, make, zone=None, soft=False):
    if home_of(path).exists():
        return

    drawing = make()
    save(drawing if isinstance(drawing, Image.Image) else painted(drawing, zone), path, 64, soft)
    print(path)


def write_kits():
    from bm_kit_trial import kit
    from bm_kits import KITS, pictures_of

    import bm_kit_trial
    zones = dict(bank='field', cause='moat', deck='field', rubble='field', roof='roof', heap='heap', **{'pass': 'pass'})
    for name in KITS:
        if not (GAME / ROOT / f'kit-bm-{name}.png').exists():
            for part, picture in pictures_of(kit(zones[name]), [bm_kit_trial.STONES]).items():
                write(f'{ROOT}/{part}-bm-{name}.png', lambda: picture, soft=True)


if __name__ == '__main__':
    for name, (make, zone) in DECKS.items():
        write(f'{ROOT}/decks/{name}.png', make, zone)

    for name, (make, zone) in DRESS.items():
        write(f'{ROOT}/dress/{name}.png', make, zone)

    row = lambda: Image.fromarray(np.hstack([np.asarray(painted(thicket(share, 5), 'moat')) for share in (1, 0.6, 0.24)]))
    write('sprites/lake/bm-fence.png', row)
    write(f'{ROOT}/ride/hoist-shaft.png', lambda: shaft((0, 684), 684, 'pass'))
    write(f'{ROOT}/ride/hoist.png', hoist)
    write_kits()
