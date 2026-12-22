"""Lotus in the near water of the Old Moat, seen from the raft's own height: broad leaves held up on their
stalks, their tops in the sun and their undersides dark, cream flowers and buds, and torn pads lying on the
water. Each leaf is drawn afresh, so no two are the same. Called by sp_zone_raft_near.py and
sp_zone_raft_trunks.py.
"""
import numpy as np
from PIL import Image

# dark teal shade, olive in the half light, the sunlit top, its rim
LEAF = [(20, 46, 54), (34, 66, 66), (66, 86, 56), (98, 114, 62), (132, 146, 76), (178, 184, 108)]
# the underside of a leaf held against the light
UNDER = [(26, 60, 64), (44, 84, 76)]
STALK = [(28, 58, 60), (74, 92, 58)]
PETAL = {'o': (246, 236, 200), 'c': (232, 210, 160), 's': (196, 166, 118), 'd': (140, 124, 92), 'g': (212, 164, 72)}
SHADOW, LAP = (22, 62, 70), (196, 226, 208)
OPEN = [
    '......o......',
    '..o..ooo..o..',
    '..oo.oco.oo..',
    'o..oococoo..o',
    'oocococococoo',
    '.ocscogocsco.',
    '..sccsgsccs..',
    '....sdsds....',
]
BUD = ['..o..', '.oo..', '.ooc.', 'oococ', 'oocsc', '.csd.', '..d..']


def put(out, x, y, tone):
    if 0 <= y < out.shape[0] and 0 <= x < out.shape[1]:
        out[y, x] = (*tone, 255)


def stamped(out, rows, x, y):
    # a flower, its middle at x, its last row at y
    for up, row in enumerate(reversed(rows)):
        for across, tone in enumerate(row):
            if tone in PETAL:
                put(out, x + across - len(row) // 2, y - up, PETAL[tone])


def stalk(out, x, y, foot, lean):
    # up out of the water with a little bow in it
    for row in range(y, foot + 1):
        share = (foot - row) / max(1, foot - y)
        column = round(x + lean * (1 - share) ** 1.6)
        put(out, column, row, STALK[1])
        put(out, column + 1, row, STALK[0])


def rim(wide, rng, tall):
    # the leaf's own outline, column by column: (offset, far row, near row), two or three slow waves round it
    half, late, waves = wide / 2, rng.uniform(0, 6, 2), rng.uniform(1.6, 2.6, 2)
    for dx in range(-round(half), round(half) + 1):
        u = dx / (half + 0.4)
        bow = np.sqrt(max(0, 1 - u * u))
        over, under = (np.sin(u * waves[i] * 3 + late[i]) * min(1, bow * 1.3) for i in (0, 1))
        yield dx, u, -tall * bow - 0.8 * over, tall * bow + 1.1 * under


def leaf(out, x, y, wide, rng, tilt=0.0):
    """a leaf seen from a little over its rim: a shallow dish in the sun, veins running out from its middle,
    its near rim turned up into the light over a dark underside"""
    tall = max(2.4, wide * 0.17)
    for dx, u, far, near in rim(wide, rng, tall):
        top, foot = round(y + far + tilt * dx), round(y + near + tilt * dx)
        for row in range(top, foot + 1):
            down = (row - y - tilt * dx) / tall
            vein = abs(np.sin(np.arctan2(down, u + 0.01) * 3.0)) < 0.2 and np.hypot(u, down) > 0.25
            tone = 4 - (u > 0.05) - (u > 0.62) - vein - (np.hypot(u * 2, down) < 0.4)
            put(out, x + dx, row, LEAF[max(1, tone)])

        put(out, x + dx, foot, LEAF[5 if u < 0.2 else 4])
        put(out, x + dx, top, LEAF[4 if u < 0.4 else 3])
        if abs(u) < 0.86:
            put(out, x + dx, foot + 1, LEAF[0])


def underleaf(out, x, y, wide, rng, tilt=0.0):
    """one held over the eye: its dark underside, ribbed, and a line of sun along its upper rim"""
    tall = max(2.6, wide * 0.2)
    for dx, u, far, near in rim(wide, rng, tall):
        top, foot = round(y + far + tilt * dx), round(y + near * (0.3 + 0.7 * abs(u)) + tilt * dx + 1)
        for row in range(top, foot + 1):
            rib = int((dx + (row - y) * np.sign(dx)) % 6 == 0)
            put(out, x + dx, row, UNDER[rib])

        put(out, x + dx, top, LEAF[4 if u < 0.3 else 2])


def pad(out, x, y, wide, rng):
    """a pad lying on the water: a sliver, its near edge in shade, a bite out of it, the water lapping round"""
    bite = int(rng.integers(2, max(3, wide - 3)))
    for dx in range(wide):
        edge = min(dx, wide - 1 - dx)
        if dx in (bite, bite + 1):
            continue

        if edge > 1:
            put(out, x + dx, y - 1, LEAF[4 if dx < wide * 0.6 else 3])

        put(out, x + dx, y, LEAF[3 if dx < wide * 0.6 else 2])
        if edge > 0:
            put(out, x + dx, y + 1, SHADOW)

    for end in (x - 2, x + wide + 1):
        put(out, end, y + 1, LAP)

    if rng.random() < 0.5:
        put(out, x + (0 if rng.random() < 0.5 else wide - 1), y - 2, LEAF[5])


# leaf and flower far out on the open water, the air of the distance in them already
FAR_PAD, FAR_FLOWER = [(74, 112, 108), (112, 136, 96), (150, 162, 104)], [(236, 226, 188), (206, 190, 150)]


def floating(water):
    """small pads in loose groups far out, each a sliver with its lit side to the left and the water dark under it"""
    out, rng = np.asarray(water.convert('RGBA')).copy(), np.random.default_rng(45)
    x = 14
    while x < out.shape[1] - 40:
        row = int(rng.integers(3, 17))
        for _ in range(int(rng.integers(1, 5))):
            left, y, wide = x + int(rng.integers(-12, 26)), row + int(rng.integers(-2, 3)), int(rng.integers(4, 9)) + row // 5
            for dx in range(wide):
                put(out, left + dx, y, FAR_PAD[2 if dx < wide * 0.55 else 1])
                if 0 < dx < wide - 1:
                    put(out, left + dx, y + 1, FAR_PAD[0])

            if rng.random() < 0.3:
                for dx, up, tone in ((0, 1, 0), (1, 1, 1), (-1, 1, 0), (0, 2, 0)):
                    put(out, left + wide // 2 + dx, y - up, FAR_FLOWER[tone])

        x += int(rng.integers(38, 84))

    return Image.fromarray(out, 'RGBA')


def cluster(width, height, parts, seed):
    """parts, the furthest first: ('leaf' | 'under', x, y, wide, foot, tilt), ('open' | 'bud', x, y, foot),
    ('pad', x, y, wide)"""
    out = np.zeros((height, width, 4), np.uint8)
    rng = np.random.default_rng(seed)
    for kind, x, y, *rest in parts:
        if kind == 'pad':
            pad(out, x, y, rest[0], rng)
        elif kind in ('leaf', 'under'):
            wide, foot, tilt = rest
            stalk(out, x, y, foot, int(rng.integers(-3, 4)))
            (leaf if kind == 'leaf' else underleaf)(out, x, y, wide, rng, tilt)
        else:
            stalk(out, x, y, rest[0], int(rng.integers(-2, 3)))
            stamped(out, OPEN if kind == 'open' else BUD, x, y)

    return out
