"""What lives in the Lion Terrace's face (sp_zone_terrace_face.py): the fig's roots down its joints,
ferns out of its cracks, moss on its ledges, a candle somebody keeps in a niche, the spout the flags
drain by, and dry grass and leaves along the lip.
"""
from sp_zone_terrace_corner import niche
from sp_zone_terrace_growth import creeper, fern, leaf, tapering, tuft
from sp_zone_terrace_stone import MOSS, STONE, crack, lichen, moss

# each root by the way it found: (its path, how wide it sets out); what branches off is a path of its own
ROOTS = [
    # over the lip where the band has fallen, down one joint, along the next, and down again
    ([(157, 184), (156, 190), (158, 195), (157, 201), (159, 206), (163, 211), (164, 216)], 4),
    ([(157, 197), (151, 200), (143, 200), (139, 203), (138, 211)], 2),
    ([(159, 205), (154, 209), (153, 215)], 2),
    # out of the pavilion's foot, slanting away along the courses
    ([(338, 176), (336, 181), (330, 186), (322, 188), (317, 193), (316, 202), (312, 208), (311, 216)], 4),
    ([(331, 186), (333, 193), (331, 199), (333, 205)], 2),
    ([(316, 199), (321, 204), (322, 212)], 2),
    ([(214, 196), (211, 201), (213, 207)], 2),
]
FERNS = [(232, 200, False, 4), (300, 193, True, 5), (118, 203, False, 3), (88, 196, True, 4)]
CRACKS = [(146, 198, 8, 1), (250, 199, 7, -1), (292, 190, 12, 1), (360, 209, 7, 1), (196, 210, 6, -1)]
CREEPERS = [(141, 188, 7), (251, 188, 9), (372, 180, 10), (98, 180, 8)]
NICHE = (350, 190)
SPOUT = (186, 189)


def spout(paint, x, y):
    """a stone spout under the flags, its mouth dark, the wet it leaves down the wall"""
    for column in range(6):
        paint.put(x + column, y, STONE[0])
        paint.put(x + column, y + 1, STONE[2])
        paint.put(x + column, y + 2, STONE[5])

    paint.put(x + 2, y + 1, STONE[9])
    paint.put(x + 3, y + 1, STONE[9])
    for row in range(3, 17):
        paint.over(x + 2 + (row > 9), y + row, STONE[7], 0.45)
        if row % 4 == 0:
            paint.over(x + 3, y + row, MOSS[2], 0.6)


def dress_face(paint, walk, base_top, rng):
    for x, y, length, lean in CRACKS:
        crack(paint, x, y, length, rng, lean=lean)

    niche(paint, *NICHE)
    spout(paint, *SPOUT)
    for points, wide in ROOTS:
        tapering(paint, points, wide, rng)

    for x, y, flip, fronds in FERNS:
        fern(paint, x, y, rng, fronds=fronds, flip=flip)

    for start in (64, 104, 150, 196, 226, 286, 350):
        x = start + int(rng.integers(0, 14))
        moss(paint, x, base_top(x), int(rng.integers(5, 14)), rng)

    for start in (40, 130, 210, 300, 362):
        x = start + int(rng.integers(0, 10))
        moss(paint, x, walk(x) + 12, int(rng.integers(4, 9)), rng, hang=2)

    for x, y, length in CREEPERS:
        creeper(paint, x, y, length, rng)

    lip(paint, walk, rng)


def lip(paint, walk, rng):
    """dry grass in the flags' joints, leaves blown against them, lichen on their edge"""
    for x in range(72, 392, 9):
        at = x + int(rng.integers(-3, 4))
        if rng.random() < 0.55:
            tuft(paint, at, walk(at) + 1, rng, tall=4, dry=rng.random() < 0.7)
        elif rng.random() < 0.6:
            leaf(paint, at, walk(at) + 1, rng)

        if rng.random() < 0.3:
            lichen(paint, at + 4, walk(at) + 2, rng)
