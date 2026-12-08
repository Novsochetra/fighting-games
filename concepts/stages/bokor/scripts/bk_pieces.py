"""Which piece of which sheet each Bokor dress piece is, and its size in world pixels (prompts.md):
('h', n) n rows tall, ('w', n) n columns wide. Indices are the sheet's pieces in reading order.
"""

# sheets cut with a smaller join, so pieces standing close stay apart, or by clear columns
JOINS = {
    'bk-hide-heath': 3, 'bk-dress-raiders': 2, 'bk-church': 3, 'bk-church-b': 3, 'bk-pagoda': 3,
    'bk-gate-break': 3, 'bk-chandelier': 3, 'bk-floor-break': 3, 'bk-platforms': 3, 'bk-life-crow': 3,
    'bk-tile-road-dress': 4, 'bk-tile-heath-dress': 4, 'bk-tile-terrace-dress': 4,
    'bk-tile-cellar-dress': 4, 'bk-tile-roof-dress': 4, 'bk-bridge-stone': 9, 'bk-tile-road-face': 3, 'bk-tile-heath-steps': 3, 'bk-life-small': 3, 'bk-life-bats': 3,
}
# sheets cut at given painting columns, their things touching: the barrels, the boiler, the cart
COLUMNS = {'bk-hide-cellar': [(0, 500), (500, 940), (940, 1368)]}


def run(sheet, names, size):
    return {name: (sheet, i, size) for i, name in enumerate(names) if name}


def sized_run(sheet, named):
    return {name: (sheet, i, size) for i, (name, size) in enumerate(named) if name}


HIDING = {
    'hide-car': ('bk-hide-car', 0, ('w', 78)),
    **sized_run('bk-hide-road', [('hide-tank', ('h', 38)), ('landslide', ('w', 60)), ('hide-drums', ('h', 42))]),
    **sized_run('bk-hide-heath', [
        ('hide-fountain', ('h', 38)), ('hide-lion', ('h', 48)), ('hide-roof', ('w', 55)), ('well', ('h', 42)),
    ]),
    **sized_run('bk-hide-hotel', [('hide-furniture', ('h', 42)), ('hide-trolley', ('h', 44)), ('hide-piano', ('fit', 58, 42))]),
    **sized_run('bk-hide-cellar', [('hide-barrels', ('fit', 48, 50)), ('boiler', ('h', 46)), ('hide-cart', ('h', 46))]),
}

LAMPS = sized_run('bk-lamps', [
    ('wall-lamp', ('h', 24)), ('wall-lamp-lit', ('h', 24)), ('hurricane-lit', ('h', 12)),
    ('candles-lit', ('h', 10)), ('candles-lit-b', ('h', 10)),
    ('lantern-0', ('h', 24)), ('lantern-1', ('h', 24)), ('lantern-2', ('h', 24)),
    ('bell-0', ('h', 16)), ('bell-1', ('h', 16)),
])

ROOF_PROPS = sized_run('bk-roof-props', [
    ('chimney', ('h', 40)), ('roof-tank', ('h', 42)), ('lamp-post', ('h', 60)), ('lamp-post-lit', ('h', 60)),
    ('lantern-rack', ('h', 30)), ('lean-to', ('h', 34)), ('oil-tins', ('h', 22)), ('bell-frame', ('h', 30)),
])

STORY = {
    **sized_run('bk-dress-offerings', [
        ('spirit-house', ('h', 30)), ('candle-rock', ('h', 14)), ('offering-tray', ('h', 12)),
        ('incense-lamps', ('h', 14)), ('oil-lamps', ('w', 18)), ('incense-tin', ('h', 14)),
        ('lotus-bowl', ('h', 12)), ('krama-cairn', ('h', 16)), ('marigolds', ('h', 12)),
    ]),
    **sized_run('bk-dress-raiders', [
        ('tarp-cache', ('h', 24)), ('cold-pot', ('h', 16)), ('sickle-rack', ('h', 28)), ('lantern-crate', ('h', 22)),
        ('lookout-stool', ('h', 26)), ('rope-coil', ('h', 14)), ('bedrolls', ('h', 14)), ('cape-frame', ('h', 30)),
        ('hat-frame', ('h', 30)),
    ]),
}

DRESSING = {
    **run('bk-tile-road-dress', [f'road-{i}' for i in range(11)], ('h', 14)),
    **run('bk-tile-heath-dress', [f'heath-{i}' for i in range(11)], ('h', 14)),
    **run('bk-tile-terrace-dress', [f'terrace-{i}' for i in range(12)], ('h', 16)),
    **run('bk-tile-cellar-dress', [f'cellar-{i}' for i in range(9)], ('h', 14)),
    **run('bk-tile-roof-dress', [f'roof-{i}' for i in range(13)], ('h', 12)),
}

SET_PIECES = {
    'church': ('bk-church', 0, ('h', 120)),
    'pagoda': ('bk-pagoda', 0, ('w', 136)),
    'gate': ('bk-gate-break', 0, ('h', 95)),
    'gate-left': ('bk-gate-break', 1, ('h', 95)),
    'gate-right': ('bk-gate-break', 2, ('h', 95)),
    **sized_run('bk-chandelier', [('chandelier', ('h', 35)), ('chandelier-falling', ('h', 30)), ('chandelier-heap', ('w', 48))]),
    # the raiders' furniture barricade in the kitchens, whole: a table on its side, a mattress, sandbags
    'barricade': ('bk-barricade-break', 0, ('w', 40)),
    **sized_run('bk-floor-break', [('floor-whole', ('w', 80)), ('floor-sag', ('w', 80)), ('floor-hole', ('w', 80))]),
    **sized_run('bk-cable-stations', [('station-foot', ('h', 90)), ('station-head', ('h', 90))]),
    **sized_run('bk-bridge-stone', [('bridge-whole', ('w', 80)), ('bridge-half', ('w', 40))]),
    **sized_run('bk-life-crow', [('crow-0', ('h', 12)), ('crow-1', ('h', 7)), ('crow-2', ('h', 12)), ('crow-3', ('h', 7))]),
}

BODY = {
    'road-body-fern': ('bk-tile-road-dress', 0, ('h', 10)),
    'heath-boulder': ('bk-tile-heath-steps', 0, ('w', 28)),
}

LIFE = {
    'frog-0': ('bk-life-small', 0, ('h', 5)),
    'frog-1': ('bk-life-small', 2, ('h', 6)),
    'moth-0': ('bk-life-small', 5, ('h', 4)),
    'moth-1': ('bk-life-small', 7, ('h', 4)),
    'cat': ('bk-life-small', 9, ('h', 11)),
    'rat': ('bk-life-small', 11, ('h', 5)),
    'owl': ('bk-life-small', 12, ('h', 10)),
    'bat-hang-0': ('bk-life-bats', 6, ('h', 9)),
    'bat-hang-1': ('bk-life-bats', 7, ('h', 9)),
}

TABLE = {**LIFE, **BODY, **HIDING, **LAMPS, **ROOF_PROPS, **STORY, **DRESSING, **SET_PIECES}
