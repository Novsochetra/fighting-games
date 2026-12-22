"""The far wood behind the Dry Forest's road, whose leaves all ended on one row over trunks that stood like a
row of arches: its eaves drop in bunches at some places and open to the light at others, two of its thin trunks
are gone so a gap is wide, and leaves close two more. Laid on the wood of `forest-mid` (sp_layers_west_forest.py).
"""
import numpy as np
from PIL import Image

from sp_zone_forest_ink import chances
from sp_zone_forest_leaves import hand
from sp_zone_forest_panes import uneven

# the wood's own ochre, from the shade in its leaves to the ones the light comes through
OCHRE = ['81693c', '92783f', '9c844f', 'a98e60', 'b5966e', 'c8ac80', 'd2bd90']
# the row the painting's leaves end on
EDGE = 55
# the row they begin on, under the crowns overhead: a slit of sky lay along it, as straight as a rule
ROOF = 27
# the shade between those crowns and these leaves
DIM = ['5b4d38', '66563a', '715e3b', '7d673b']
# bunches that drop under it: (their middle, half their width, how far down they come)
DROPS = [(14, 17, 14), (72, 26, 25), (118, 12, 11), (196, 21, 19), (262, 15, 27), (330, 30, 16), (398, 14, 25), (452, 24, 21), (512, 14, 13)]
# openings that go up into it
RISES = [(42, 12, 13), (152, 22, 19), (228, 11, 11), (292, 15, 17), (368, 16, 20), (424, 9, 10), (486, 14, 16)]
# trunks taken out, each by the light beside it: (first column, past the last, columns to the light)
GONE = [(57, 67, -11), (153, 164, -12), (242, 250, -9), (377, 386, -9)]
TRUNKS_FOOT = 160
# the haze of the farther crowns, seen where the eaves open
HAZE = [(203, 195, 157), (193, 188, 154), (212, 204, 166)]
# and the light between the trunks under them
GLOW = (246, 215, 158)


def reach(shape, x, seed):
    at, half, deep = shape
    share = abs(x - at) / half

    return 0 if share >= 1 else deep * (1 - share ** 2.2) ** 0.7 * (1 + 0.16 * np.sin(x / 4.3 + seed))


def is_trunk(colour):
    red, green, blue = (int(one) for one in colour[:3])

    return red < 188 and abs(red - green) < 14 and red - blue < 40


def widened(values):
    for left, right, aside in GONE:
        values[EDGE + 6:TRUNKS_FOOT, left:right] = values[EDGE + 6:TRUNKS_FOOT, left + aside:right + aside]
        # what is left of its boughs beside it goes into the haze with it
        for x in range(left - 12, right + 12):
            if is_trunk(values[EDGE + 45, x]):
                continue

            for y in range(EDGE + 2, EDGE + 28):
                if is_trunk(values[y, x]):
                    values[y, x, :3] = HAZE[(x + y) % 2] if y < EDGE + 12 else GLOW


def opened(values, shape, seed, chance):
    """the leaves over the edge give way to the farther crowns' haze, and the trunks there go on up"""
    at, half, _ = shape
    for x in range(max(0, at - half), min(values.shape[1], at + half + 1)):
        top, under = EDGE + 4 - int(reach(shape, x, seed)), values[EDGE + 22, x].copy()
        for y in range(top, EDGE + 7):
            haze = HAZE[chance.choice([0, 0, 0, 1, 1, 2]) if (x // 2 + y // 2) % 3 else 0]
            values[y, x, :3] = under[:3] if is_trunk(under) else haze


def fringed(values, shape, seed, chance):
    """small hands of leaves along an opening's rim, the light coming through them"""
    at, half, _ = shape
    for x in range(max(3, at - half), min(values.shape[1] - 3, at + half + 1), 4):
        tone = chance.choice([2, 3, 4, 5])
        hand(values, (x, EDGE - reach(shape, x, seed)), (OCHRE[tone], OCHRE[tone + 1]), chance, long=chance.uniform(3, 5), spread=3)


def dropped(values, shape, seed, chance):
    at, half, _ = shape
    for y in np.arange(shape[2] + 2, -7, -4):
        for x in np.arange(at - half + chance.uniform(0, 4), at + half, 5.5):
            deep = reach(shape, x, seed)
            if y > deep or not 3 < x < values.shape[1] - 3:
                continue

            # the shade is up in the leaves, the light in the ones that end them
            tone = int(np.clip(round(1.2 + 3.2 * (y / max(6, deep)) ** 3 + chance.uniform(-1, 1)), 0, 5))
            hand(values, (x, EDGE + y - 4), (OCHRE[tone], OCHRE[tone + 1]), chance, long=chance.uniform(3.5, 5.5), spread=3.6)


def roofed(values, chance):
    """leaves go on up from where the painting's began, dimmer as they go, into the crowns overhead"""
    width = values.shape[1]
    values[ROOF - 11:ROOF + 2] = [int(DIM[0][i:i + 2], 16) for i in (0, 2, 4)] + [255]
    for number, y in enumerate(range(ROOF - 12, ROOF + 9, 3)):
        for x in np.arange(3 + (number % 3) * 2, width - 3, 6.5):
            tone = int(np.clip(round(number * 0.55 + chance.uniform(-1, 1)), 0, 4))
            spot = (x + chance.uniform(-2, 2), y + chance.uniform(-2, 2.5))
            hand(values, spot, ((DIM + OCHRE[1:3])[tone], (DIM + OCHRE[1:3])[tone + 1]), chance, long=chance.uniform(4, 6.5), spread=3.6)


def broken(wood):
    values = np.asarray(wood.convert('RGBA')).copy()
    roofed(values, chances(39))
    widened(values)
    uneven(values)
    for seed, shape in enumerate(RISES):
        opened(values, shape, seed, chances(40 + seed))

    for seed, shape in enumerate(RISES):
        fringed(values, shape, seed, chances(60 + seed))

    for seed, shape in enumerate(DROPS):
        dropped(values, shape, seed + 9, chances(80 + seed))

    return Image.fromarray(values, 'RGBA')
