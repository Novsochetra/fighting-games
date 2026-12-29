"""The towers' painted dressing: offerings on the warm grey paving, the cold fire bowl, the fallen
cornice and laterite, the bell pavilion and the hoist's head frame.
"""
from pb_dress_cave_flame import lit
from pb_dress_cave_tools import cut, despeckled, moving, still


def small(index):
    return cut('tile-summit-dress-r2', index, 140)


def part(piece, left, right):
    """One thing out of a box that holds two, its stray flecks dropped."""
    piece = despeckled(piece.crop((left, 0, right, piece.height)), 14)

    return piece.crop(piece.getchannel('A').getbbox())


def offerings():
    lamp, lamp_spots = lit(small(9).crop((0, 6, 29, 24)), [(27, 3)], 'candle')
    row, row_spots = lit(small(4), [(x, 2) for x in (8, 12, 16, 20, 24)], 'candle')

    return {
        'tw-grass-dry': still(part(small(0), 0, 12), sink=1),
        'tw-boulder': still(part(small(0), 12, 32), sink=2),
        'tw-frangipani': still(small(1), sink=2),
        'tw-marigold-pot': still(small(2), sink=1),
        'tw-joss-can': still(small(3), sink=1),
        'tw-candle-stone': moving(row, 6, lit=row_spots, sink=1),
        'tw-sticks': still(small(5), sink=1),
        'tw-bamboo-roll': still(small(6), sink=1),
        'tw-stele': still(small(7), sink=1),
        'tw-brass-pot': still(part(small(8), 0, 21), sink=1),
        'tw-paving-fern': still(part(small(8), 21, 44), sink=1),
        'tw-stone-lamp': moving(lamp, 7, lit=lamp_spots, sink=2),
    }


def masonry():
    prop = lambda index: cut('summit-props', index, 130)
    other = lambda index: cut('summit-props-r2', index, 140)

    return {
        'tw-baluster': still(prop(0), sink=1),
        'tw-pilaster': still(prop(1), behind=True, sink=1),
        'tw-pedestal': still(prop(2), sink=1),
        'tw-laterite-pier': still(prop(3), behind=True, sink=1),
        'tw-cornice-long': still(other(0), sink=1),
        'tw-plinth': still(other(1), sink=1),
        'tw-laterite-pair': still(other(2), behind=True, sink=1),
    }


def landmarks():
    return {
        'tw-bowl-cold': still(cut('braziers', 0), sink=1),
        'tw-woodpile': still(cut('braziers', 3), sink=1),
        'tw-head-frame': still(cut('hoist-stations', 1, 170), behind=True, sink=1),
        'tw-spirit-lamp': still(cut('summit-near', 1, 240), behind=True, sink=1),
        'tw-door-frame': still(cut('summit-near', 2, 240), behind=True, sink=1),
    }


def near_things():
    """The painting's left run holds the naga ends, the frangipani and the bell pavilion in one."""
    run = cut('summit-near', 0, 240)

    return {
        'tw-naga-ends': still(part(run, 0, 56), behind=True, sink=1),
        'tw-frangipani-tree': still(part(run, 56, 110), behind=True, sink=1),
        'tw-bell-pavilion': still(part(run, 110, run.width), behind=True, sink=1),
    }


def tower_pieces():
    out = {}
    for maker in (offerings, masonry, landmarks, near_things):
        out |= maker()

    return out
