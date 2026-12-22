"""Which thing of which sheet is which piece of the hill's dressing, and how wide it stands.

name: (sheet, index, width in game pixels, options). Options: `plant`, `mirror`, `colours`, `share`
(how much of the foot must touch the ground), `stone` (of the zone's own ground: true, or the share
of its height that is), `rock` (the cave's).
The hero is 34 tall.
"""
FOOT2, FOOT3 = 'tile-foot-dress-r2', 'tile-foot-dress-r2b'
BRICK, BRICK2, BRICK3 = 'tile-terrace-dress', 'tile-terrace-dress-r2', 'tile-terrace-dress-r2b'
COURT3 = 'tile-summit-dress-r2b'
RAID2 = 'dress-raiders-r2'
PLANT = {'plant': True}
STONE = {'stone': True}
ROCK = {'rock': True}

CUT = {
    'cut-chips-1': (FOOT3, 1, 17, STONE),
    'cut-fern-0': (FOOT2, 5, 30, PLANT),
    'cut-fern-1': (FOOT3, 4, 23, PLANT),
    'cut-boulder-0': (FOOT2, 6, 26, {}),
    'cut-boulder-1': (FOOT3, 5, 18, {}),
    'cut-jar-0': (FOOT2, 7, 17, {}),
    'cut-roller': (FOOT3, 6, 20, {}),
    'cut-flower-0': (FOOT2, 9, 17, PLANT),
    'cut-leaves-0': (FOOT2, 10, 17, {}),
    'cut-fig': ('foot-near', 3, 84, {'colours': 32, 'share': 0.3}),
}

CAVE = {
    'cave-fern': ('tile-cave-dress', 11, 18, {}),
}

TERRACE = {
    'terrace-fern-0': (BRICK2, 2, 28, PLANT),
    'terrace-fern-1': (BRICK3, 2, 24, PLANT),
    'terrace-petals': (BRICK, 4, 11, {}),
    'terrace-sprig': (BRICK3, 3, 14, {'share': 0.1}),
    'terrace-rope': (BRICK, 7, 15, {}),
    'terrace-finial-1': (BRICK2, 8, 20, STONE),
    'terrace-grass-0': (BRICK3, 8, 17, PLANT),
    'terrace-grass-1': (BRICK2, 9, 15, PLANT),
}

COURT = {
    'court-grass-1': (COURT3, 1, 15, PLANT),
}

RAIDERS = {
    'raid-bedrolls-1': (RAID2, 6, 32, {}),
    'raid-sack-0': (RAID2, 9, 14, {}),
}

# each hides a raider: 36 tall and 30 wide or more
COVERS = {
    'cut': {
        'hide-blocks': ('hide-foot', 1, 64, {'mirror': True, 'stone': 0.8}),
    },
    'cave': {
        'hide-stalagmites': ('hide-cave-r2', 0, 52, ROCK),
        'hide-sledge': ('hide-cave-r2', 2, 72, {}),
    },
    'terrace': {
        'hide-tarp-wall': ('hide-terrace-r2b', 1, 44, STONE),
        'hide-loot': ('hide-terrace', 2, 48, {}),
    },
}
