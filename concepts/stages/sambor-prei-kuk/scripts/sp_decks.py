"""The decks walked on that are pictures (`decks/<name>.png`), each at the size it was painted: what does
not fit gives up lines of its plain middle and is never scaled. WALK is the row the feet stand on; a deck
on legs is drawn for the rise in its row of LEGGED and stands two rows into the ground.

    python3 sp_decks.py [--look]
"""
import numpy as np
from PIL import Image

from sp_decks_brace import braced
from sp_dress_kit import ZONES, clean, cut, dice, folded, main, toned, trimmed
from sp_roots import FIG_ROOT, dot, strand

# sheet, box, then the painted columns and rows (from, to) that may be dropped or laid again
FRAMES = {
    'bamboo': ('sp-platforms', (54, 49, 643, 362), 'ra', (34, 76), (26, 44), dict(sat=0.62, wash=((186, 158, 112), 0.18))),
    'stone': ('sp-platforms', (715, 54, 1312, 361), 'te', (42, 70), (30, 46), dict(sat=0.7, wash=((150, 140, 118), 0.22))),
    'brick': ('sp-platforms', (55, 431, 643, 739), 'fi', (40, 70), (28, 48), dict(sat=0.66)),
    'moulded': ('sp-platforms', (715, 436, 1313, 739), 'te', (45, 66), (34, 50), dict(sat=0.7, wash=((150, 140, 118), 0.22))),
    'boardwalk': ('sp-boardwalk', (109, 77, 816, 293), 'mo', (29, 83), (16, 26), dict(sat=0.9, wash=((150, 118, 80), 0.3))),
    'trestle': ('sp-boardwalk', (856, 431, 1248, 692), 'mo', (24, 36), (14, 32), dict(sat=0.9, wash=((150, 118, 80), 0.3))),
}
LEGGED = {
    'sp-bamboo-64': ('bamboo', 64, 48), 'sp-bamboo-80': ('bamboo', 80, 48),
    'sp-bamboo-112': ('bamboo', 112, 48), 'sp-bamboo-low-64': ('bamboo', 64, 32), 'sp-bamboo-tall-64': ('bamboo', 64, 64),
    'sp-stone-64': ('stone', 64, 48), 'sp-stone-80': ('stone', 80, 48), 'sp-stone-low-64': ('stone', 64, 32),
    'sp-brick-64': ('brick', 64, 48), 'sp-brick-80': ('brick', 80, 48), 'sp-brick-112': ('brick', 112, 48),
    'sp-moulded-80': ('moulded', 80, 48), 'sp-moulded-112': ('moulded', 112, 48),
    'sp-boardwalk-64': ('boardwalk', 64, 24), 'sp-boardwalk-96': ('boardwalk', 96, 24), 'sp-boardwalk-112': ('boardwalk', 112, 32),
    'sp-trestle-48': ('trestle', 48, 40), 'sp-trestle-64': ('trestle', 64, 40),
}


def look(image, zone, *, sat=1.0, light=1.0, wash=None, colours=16):
    air = ZONES[zone]
    image = toned(image, sat * 0.92, light * air['light'], air['air'], air['share'])
    image = toned(image, air=wash[0], share=wash[1]) if wash else image

    return folded(clean(image), colours)


def kept(size, wanted, span):
    # lines of `span` go, or come again, until `wanted` are left
    start, end = span
    if wanted <= size:
        drop = size - wanted
        middle = (start + end - drop) // 2

        return [*range(max(0, middle)), *range(max(0, middle) + drop, size)]

    extra = [start + i % (end - start) for i in range(wanted - size)]

    return [*range(start), *extra, *range(start, size)]


def legged(frame, width, rise):
    sheet, box, zone, columns, rows, tone = FRAMES[frame]
    source = cut(sheet, box, whole=True, leaves=False)
    values = np.asarray(source)
    across = kept(source.width, width + 4, columns)
    down = kept(source.height, rise + 3, rows)

    done = look(Image.fromarray(values[np.ix_(down, across)], 'RGBA'), zone, **tone)

    return braced(done) if frame == 'trestle' else done


def rope_walk(width, ropes=104):
    # a plank walk on two long ropes, its deck's top painted as one lit edge
    source = cut('sp-dig-plank-walks', (416, 184, 828, 554), whole=True)
    values = np.asarray(source).copy()
    deck = np.nonzero((values[..., 3] > 0).sum(axis=1) > source.width * 0.8)[0]
    top = int(deck.min())

    # the painter showed a strip of the deck from above: it goes, and its lit rim stays
    body = np.concatenate([values[top:top + 2], values[top + 6:]])
    rope = values[8:top - 6]
    long = np.concatenate([rope] * 3)[-(ropes - 8):]
    joined = np.concatenate([long, values[top - 8:top], body])
    joined = joined[:, kept(source.width, width + 2, (26, source.width - 26))]

    return look(Image.fromarray(joined, 'RGBA'), 'di', sat=0.9, wash=((150, 112, 72), 0.3)), ropes


def rope_bridge(width):
    # posts and log ends repeated a bay at a time, a second log under the first so the way looks sound
    source = cut('sp-bridge-rope-r2b', (62, 268, 394, 452), whole=True)
    values = np.asarray(source)
    joined = np.concatenate([values[:, :6], *[values[:, 6:27]] * max(1, round(width / 21)), values[:, 48:]], axis=1)
    walk = next(row for row in range(12, joined.shape[0]) if (joined[row, :, 3] > 0).mean() > 0.85)
    under = joined[walk:walk + 5].copy()
    under[..., :3] = under[..., :3] * 0.62

    taller = np.zeros((joined.shape[0] + 4, *joined.shape[1:]), np.uint8)
    taller[walk + 4:walk + 4 + len(under)] = under
    front = joined[..., 3] > 0
    taller[:joined.shape[0]][front] = joined[front]

    return look(trimmed(Image.fromarray(taller, 'RGBA')), 'ra', wash=((176, 126, 72), 0.46)), walk + 1


def cord(values, rng, x, top, bottom, thick):
    # a root that bears a load runs taut and keeps its thickness
    for y in range(top, bottom):
        for i in range(thick):
            dot(values, round(x) + i, y, FIG_ROOT[0 if i == 0 else 2 if i == thick - 1 else 1])

        if rng.random() < 0.18:
            x = min(max(1, x + int(rng.integers(-1, 2))), values.shape[1] - thick - 1)


def root_bridge(width):
    # the painted root pulled level a column at a time, its own small roots still hanging at both ends
    source = np.asarray(cut('sp-tile-fig-roots', (706, 68, 1329, 336), whole=True))
    columns = kept(source.shape[1], width + 8, (30, 58))
    if width + 8 > source.shape[1]:
        middle = [*range(30, 60), *range(60, 30, -1)]
        columns = [*range(30), *(middle * 3)[:width + 8 - source.shape[1]], *range(30, source.shape[1])]

    body = source[:, columns]
    out = np.zeros((44, body.shape[1], 4), np.uint8)
    for x in range(body.shape[1]):
        rows = np.nonzero(body[:, x, 3])[0]
        column = body[rows.min():, x][:42]
        out[1:1 + len(column), x] = column

    rng = dice(f'root-bridge-{width}')
    hanging = np.zeros_like(out)
    for x in range(34, body.shape[1] - 32, 9):
        strand(hanging, rng, x, 10, int(rng.integers(14, 27)), int(rng.integers(1, 4)), FIG_ROOT, 0.6, 0.06)

    empty = out[..., 3] == 0
    out[empty] = hanging[empty]

    return look(Image.fromarray(out, 'RGBA'), 'fi', sat=0.62, wash=((176, 172, 142), 0.2)), 2


def hung_slab(width, ropes=96):
    # a slab of the fallen roof caught in the fig's roots, which go up out of sight
    slab = cut('sp-platforms', (715, 54, 1312, 361), whole=True).crop((0, 0, 111, 13))
    values = np.asarray(slab)[:, kept(111, width + 2, (20, 90))]
    out = np.zeros((ropes + 24, width + 2, 4), np.uint8)
    rng = dice(f'hung-slab-{width}')
    for x in (5, width - 9):
        for side, thick in ((0, 3), (3, 2), (-2, 1)):
            cord(out, rng, x + side, 0, ropes + 13, thick)

    out[ropes:ropes + 13] = np.where(values[..., 3:] > 0, values, out[ropes:ropes + 13])
    for x in (4, 9, width - 10, width - 5):
        strand(out, rng, x, ropes - 3, int(rng.integers(16, 25)), 2, FIG_ROOT, 0.7, 0.1)

    for x in range(14, width - 12, 8):
        strand(out, rng, x, ropes + 12, int(rng.integers(4, 11)), 1, FIG_ROOT, 0.6)

    return look(Image.fromarray(out, 'RGBA'), 'fi', sat=0.7), ropes + 1


def moat_ledge(width):
    # the painted causeway edge: its left steps go, both ends are cut stone
    source = cut('sp-ledge-moat', None, whole=True, leaves=True)
    upper = np.asarray(source)[:62]
    rows = np.nonzero((upper[..., 3] > 0).mean(axis=1) > 0.6)[0]
    top = int(rows.min())
    columns = np.nonzero(upper[top + 6, :, 3])[0]
    left, right = int(columns.min()), int(columns.max()) + 1
    body = upper[max(0, top - 5):, left:right]

    return look(trimmed(Image.fromarray(body[:, kept(body.shape[1], width + 4, (20, body.shape[1] - 40))], 'RGBA')), 'mo', sat=0.85, colours=20), None


SPECIAL = {
    **{f'sp-rope-walk-{width}': (rope_walk, width) for width in (48, 64, 80, 96)},
    **{f'sp-rope-bridge-{width}': (rope_bridge, width) for width in (32, 48, 64, 96, 112)},
    # the one of 96 has its own ends, from sp_zone_fig_ends.py
    **{f'sp-root-bridge-{width}': (root_bridge, width) for width in (64, 80)},
    **{f'sp-hung-slab-{width}': (hung_slab, width) for width in (48, 64)},
}


def build():
    out = {name: legged(*how) for name, how in LEGGED.items()}
    walks = {name: 1 for name in LEGGED}
    for name, (make, width) in SPECIAL.items():
        out[name], walks[name] = make(width)

    print({name: walk for name, walk in walks.items() if walk != 1})

    return out


if __name__ == '__main__':
    main(build, 'decks', folder='decks', scale=2)
